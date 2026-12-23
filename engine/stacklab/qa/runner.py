"""`stacklab qa run`: verify one chapter and record the result in ``qa/status.json``.

What is checked:

- **Examples.** Every runnable Python block runs in a fresh interpreter, in
  an empty temporary folder, with a timeout. ``expect=error`` blocks must
  fail. An ``output for=ID`` block must match the output: stdout for normal
  examples, the last line of stderr (the exception) for ``expect=error``.
- **Terminal sessions.** Every ``terminal`` block is typed into PowerShell.
- **Evidence** in ``claims.yaml`` (ADR 0006). ``run`` must name a passing
  example, ``code`` must match the referenced source, ``external-data``
  must match its file hash, ``hand`` must say who checked it and when.
- **Chapter standard 1**, per dimension.

The result per dimension is ``done`` or ``failed``, stamped with the
chapter's ``content_hash``. Any later edit makes it ``stale``
(``stacklab registry report``). Reviews, Word output and the practice ladder
are recorded by their own steps, not here.
"""

from __future__ import annotations

import hashlib
import json
import platform
import sys
import tempfile
import time
from collections.abc import Callable, Mapping
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass, field
from datetime import UTC, datetime
from itertools import product
from pathlib import Path
from typing import Any

from stacklab import registry
from stacklab.core import coderef, files, knobs, standard, syllabus
from stacklab.core.parse import Node, parse_chapter
from stacklab.core.validate import Context, load_claims, load_glossary, validate_chapter
from stacklab.lab import folder, sandbox, table, terminal
from stacklab.qa import mutants

Files = Mapping[str, str | bytes]

SCHEMA = 1
DEFAULT_TIMEOUT = 10.0
INDEPENDENT = standard.INDEPENDENT_EVIDENCE
# Dimensions this step decides. The others need their own evidence.
DECIDES = frozenset(standard.DIMENSIONS) | {"qa_report", "output_word"}


@dataclass
class ExampleRun:
    id: str | None
    line: int | None
    expect: str
    exit_code: int | None
    seconds: float
    stdout_sha256: str
    passed: bool
    problem: str = ""
    stdout: str = field(default="", repr=False)


@dataclass
class QAResult:
    chapter: str
    content_hash: str
    examples: list[ExampleRun]
    dimensions: dict[str, dict[str, Any]]
    content_errors: list[str]

    @property
    def ok(self) -> bool:
        return not self.content_errors and all(d["state"] == "done" for d in self.dimensions.values())


def _normalise(text: str) -> str:
    return "\n".join(line.rstrip() for line in text.replace("\r\n", "\n").strip("\n").split("\n"))


def run_example(
    code: str, timeout: float = DEFAULT_TIMEOUT, data: Files | None = None, stdin: str = ""
) -> tuple[int | None, str, str, float]:
    run = sandbox.run_code(code, timeout, stdin=stdin, data=data)
    return run.exit_code, run.stdout, run.stderr, run.seconds


def run_examples(
    nodes: list[Node], timeout: float = DEFAULT_TIMEOUT, chapter_dir: Path | None = None
) -> list[ExampleRun]:
    expected = {
        n.attrs["params"]["for"]: n.text or ""
        for n in nodes
        if n.type == "code" and n.attrs["lang"] == "output" and n.attrs["params"].get("for")
    }
    stdins = {
        n.attrs["params"]["for"]: n.text or ""
        for n in nodes
        if n.type == "code" and n.attrs["lang"] == "stdin" and n.attrs["params"].get("for")
    }
    runs = []
    for n in nodes:
        params = n.attrs.get("params", {}) if n.type == "code" else {}
        if n.type != "code" or n.attrs["lang"] != "python" or params.get("runnable") == "false":
            continue
        if params.get("starter") or params.get("solves"):
            continue  # exercise code: checked against its check file, not run as an example
        eid, expect = params.get("id"), params.get("expect", "ok")
        try:
            data = files.beside(nodes, chapter_dir, params) if chapter_dir else files.given(nodes, eid)
        except ValueError as exc:
            run = ExampleRun(eid, n.line, expect, None, 0.0, "", True)
            run.passed, run.problem = False, str(exc)
            runs.append(run)
            continue
        done = sandbox.run_code(n.text or "", timeout, stdins.get(str(eid), ""), data)
        code, out, err, secs = done.exit_code, done.stdout, done.stderr, done.seconds
        run = ExampleRun(eid, n.line, expect, code, round(secs, 3), hashlib.sha256(out.encode()).hexdigest(), True)
        run.stdout = out
        if code is None:
            run.passed, run.problem = False, f"timed out after {timeout:g} s"
        elif expect == "error" and code == 0:
            run.passed, run.problem = False, "expected an error, but the example ran without one"
        elif expect != "error" and code != 0:
            last = err.strip().splitlines()[-1] if err.strip() else f"exit code {code}"
            run.passed, run.problem = False, f"failed: {last}"
        elif eid in expected:
            actual = (err.strip().splitlines() or [""])[-1] if expect == "error" else out
            if _normalise(actual) != _normalise(expected[eid]):
                run.passed = False
                run.problem = f"output differs: expected {_normalise(expected[eid])!r}, got {_normalise(actual)!r}"
        if run.passed:
            run.problem = _written_problem(files.expected(nodes, eid), done.written)
            run.passed = not run.problem
        if run.passed and params.get("vary"):
            run.problem = _vary_problem(n.text or "", params["vary"], timeout, data, stdins.get(str(eid), ""))
            run.passed = not run.problem
        runs.append(run)
    return runs


def _written_problem(expected: Mapping[str, bytes], written: list[dict[str, Any]]) -> str:
    """The files shown as the result of an example must be the ones it writes."""
    there = {w["name"]: w["text"] for w in written if w["state"] != "deleted"}
    for name, content in expected.items():
        if name not in there:
            return f"file {name} after the run: the program did not write it"
        if _normalise(there[name]) != _normalise(content.decode("utf-8")):
            return f"file {name} after the run differs: got {_normalise(there[name])!r}"
    return ""


def _vary_problem(code: str, vary: str, timeout: float, data: Files | None, stdin: str) -> str:
    """The values offered for an experiment must run, and change what the reader sees (ADR 0032).

    A value may matter only together with another one, such as the two sides of an ``and``."""
    offered = knobs.parse(vary)

    def beside(others: list[knobs.Knob], values: tuple[str, ...]) -> str:
        program = code
        for other, value in zip(others, values, strict=True):
            program = knobs.with_value(program, other.name, value)
        return program

    def outputs(program: str, knob: knobs.Knob) -> set[str]:
        found = set()
        for value in knob.samples():
            exit_code, out, err, _ = run_example(knobs.with_value(program, knob.name, value), timeout, data, stdin)
            if exit_code != 0:
                last = err.strip().splitlines()[-1] if err.strip() else "timed out"
                raise ValueError(f"vary=: the program fails with {knob.name} = {value}: {last}")
            found.add(out)
        return found

    try:
        for knob in offered:
            if len(outputs(code, knob)) > 1:
                continue
            others = [k for k in offered if k != knob]
            if not any(len(outputs(beside(others, vs), knob)) > 1 for vs in product(*(k.samples() for k in others))):
                return f"vary=: {knob.name} changes nothing in the output"
    except ValueError as exc:
        return str(exc)
    return ""


def check_trace_tables(nodes: list[Node], chapter_dir: Path) -> list[str]:
    """A table to fill in asks about a line that runs a few times, and about names that get a value (ADR 0033)."""
    out = []
    for n in nodes:
        if n.type == "directive" and n.attrs["name"] == "trace":
            try:
                wrong = table.problem(*table.of(n, nodes, chapter_dir))
            except (ValueError, StopIteration) as exc:
                wrong = str(exc) or "its example is missing"
            if wrong:
                out.append(f"trace table {n.attrs['params'].get('id')}: {wrong}")
    return out


def run_terminals(nodes: list[Node], chapter_dir: Path) -> list[ExampleRun]:
    """Replay every terminal session of the chapter in PowerShell (ADR 0029)."""
    sessions = terminal.examples(nodes)

    def one(eid: str) -> ExampleRun:
        started = time.perf_counter()
        problem = terminal.run_example(eid, nodes, chapter_dir)
        text = sessions[eid].text or ""
        run = ExampleRun(eid, sessions[eid].line, "ok", 0, 0.0, hashlib.sha256(text.encode()).hexdigest(), not problem)
        run.problem, run.seconds = problem, round(time.perf_counter() - started, 3)
        return run

    with ThreadPoolExecutor(max_workers=3) as pool:
        return list(pool.map(one, sessions))


def check_folder_exercise(eid: str, name: str, start: str | None, chapter_dir: Path) -> list[str]:
    """An exercise in the learner's own folder: the reference and every ``_ok_`` script must pass, the starting
    folder and every ``_wrong_`` script must not. Each script works on a fresh copy of the starting folder."""
    checks_dir = chapter_dir / "checks"
    source = (checks_dir / f"{name}.py").read_text(encoding="utf-8")
    reference = checks_dir / f"{name}_ref.py"
    if not reference.is_file():
        return [f"exercise {eid}: no reference solution (checks/{name}_ref.py)"]
    begin = chapter_dir / "start" / f"{start}.py" if start else None
    if begin and not begin.is_file():
        return [f"exercise {eid}: start/{start}.py not found"]

    def failed(script: Path | None) -> list[str]:
        with tempfile.TemporaryDirectory(prefix="stacklab-sample-", ignore_cleanup_errors=True) as tmp:
            where = Path(tmp) / "projekt"
            where.mkdir()
            for part in (begin, script):
                if part:
                    folder.build(part.read_text(encoding="utf-8"), where)
            res = folder.run_checks(source, where)
        if res["passed"]:
            return []
        return [f"{c['title']} ({c['message']})" for c in res["checks"] if not c["passed"]] or [str(res["load_error"])]

    right = [reference, *sorted(checks_dir.glob(f"{name}_ok_*.py"))]
    wrong = sorted(checks_dir.glob(f"{name}_wrong_*.py"))
    problems = [] if wrong else [f"exercise {eid}: no known-wrong solution (checks/{name}_wrong_*.py)"]
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(failed, [*right, *wrong, None]))
    for script, reasons in zip(right, results, strict=False):
        if reasons:
            problems.append(f"exercise {eid}: the right solution {script.name} fails: {'; '.join(reasons)}")
    for script, reasons in zip(wrong, results[len(right) :], strict=False):
        if not reasons:
            problems.append(f"exercise {eid}: the known-wrong solution {script.name} passes every check")
    if not results[-1]:
        problems.append(f"exercise {eid}: the starting folder already passes every check")
    return problems


def _refused_rewrites(eid: str, name: str, code: str, stdout: str, passes: Callable[[str], bool]) -> list[str]:
    return [
        f"exercise {eid}: {name} is refused when it is only written another way: {how}"
        for how, text in mutants.rewrites(code, stdout).items()
        if not passes(text)
    ]


def check_exercises(nodes: list[Node], chapter_dir: Path, timeout: float) -> list[str]:
    """Every exercise, exam and project with ``check=`` must accept its reference solution
    (the ``solves=<id>`` block, the thread's ``projects/<id>.py``, or the program in the
    exam's solution) and each ``checks/<check>_ok_*.py``, a right program written another way.
    It must also accept each of these with comments added or formatted differently.
    It must reject each ``checks/<check>_wrong_*.py``, the previous chapter's program, and
    the reference solution spoiled in one place (``mutants``).
    The starting code must end by itself, because the learner runs it first, and must not pass yet;
    in a ``kind=modify`` task it also has to run without an error. The solution of the task that this one
    ``follows`` must not pass either: the requirement has changed."""
    from stacklab.lab.checks import run_checks, stdin_of

    solutions = {
        n.attrs["params"]["solves"]: n.text or ""
        for n in nodes
        if n.type == "code" and n.attrs["lang"] == "python" and n.attrs["params"].get("solves")
        if not n.attrs["params"].get("alt")
    }
    others: dict[str, list[tuple[str, str]]] = {}  # the solutions shown next to the reference (ADR 0031)
    for n in nodes:
        if n.type == "code" and n.attrs["params"].get("solves") and n.attrs["params"].get("alt"):
            title = f"alt={n.attrs['params']['alt']!r}"
            others.setdefault(n.attrs["params"]["solves"], []).append((title, n.text or ""))
    starters = {
        n.attrs["params"]["starter"]: n.text or ""
        for n in nodes
        if n.type == "code" and n.attrs["lang"] == "python" and n.attrs["params"].get("starter")
    }
    for n in nodes:
        if n.type == "directive" and n.attrs["name"] == "solution":
            program_in = [c for c in n.walk() if c.type == "code" and c.attrs["lang"] == "python"]
            if program_in:  # an exam's program is an example inside its solution
                solutions.setdefault(n.attrs["params"].get("for", ""), program_in[0].text or "")
    try:
        known = mutants.accepted(chapter_dir)
    except ValueError as exc:
        return [str(exc)]
    items = [
        n
        for n in nodes
        if n.type == "directive"
        and n.attrs["name"] in ("exercise", "exam", "project")
        and n.attrs["params"].get("check")
    ]

    def one(n: Node) -> list[str]:
        problems: list[str] = []
        eid, name = str(n.attrs["params"].get("id")), n.attrs["params"]["check"]
        check_file = chapter_dir / "checks" / f"{name}.py"
        if not check_file.is_file():
            return [f"exercise {eid}: checks/{name}.py not found"]
        if n.attrs["params"].get("place") == "folder":
            return check_folder_exercise(eid, name, n.attrs["params"].get("start"), chapter_dir)
        source = check_file.read_text(encoding="utf-8")
        try:
            data = files.beside(nodes, chapter_dir, n.attrs["params"])
        except ValueError as exc:
            return [f"exercise {eid}: {exc}"]
        previous = None
        if thread := n.attrs["params"].get("thread"):
            program = chapter_dir / "projects" / f"{thread}.py"
            if program.is_file():
                solutions[eid] = program.read_text(encoding="utf-8")
            before = n.attrs["params"].get("builds_on", "").split()
            previous = chapter_dir.parent / before[0] / "projects" / f"{thread}.py" if before else None
        if eid not in solutions:
            problems.append(f"exercise {eid}: no reference solution (python solves={eid})")
        else:
            res = run_checks(source, solutions[eid], timeout, data)
            if not res["passed"]:
                failed = [c["title"] for c in res["checks"] if not c["passed"]] or [str(res.get("load_error"))]
                problems.append(f"exercise {eid}: the reference solution fails: {'; '.join(failed)}")
            else:

                def passes(code: str, source: str = source, data: Files | None = data) -> bool:
                    return bool(run_checks(source, code, timeout, data)["passed"])

                problems.extend(_refused_rewrites(eid, "the reference solution", solutions[eid], res["stdout"], passes))
                gaps = mutants.unnoticed(solutions[eid], passes, known.get(eid, mutants.Known()))
                problems.extend(f"exercise {eid}: {g}" for g in gaps)
        samples = [
            (f.name, f.read_text(encoding="utf-8")) for f in sorted((chapter_dir / "checks").glob(f"{name}_ok_*.py"))
        ]
        for title, text in samples + others.get(eid, []):
            res = run_checks(source, text, timeout, data)
            if not res["passed"]:
                failed = [c["title"] for c in res["checks"] if not c["passed"]] or [str(res.get("load_error"))]
                problems.append(f"exercise {eid}: the right solution {title} fails: {'; '.join(failed)}")
            else:

                def accepts(code: str, source: str = source, data: Files | None = data) -> bool:
                    return bool(run_checks(source, code, timeout, data)["passed"])

                problems.extend(_refused_rewrites(eid, title, text, res["stdout"], accepts))
        if eid in starters:
            started = sandbox.run_code(starters[eid], timeout, stdin_of(source), data)
            endless = n.attrs["params"].get("kind") == "debug" and n.attrs["params"].get("endless") == "true"
            if started.timed_out != endless:
                problems.append(f"exercise {eid}: the starting code {'ends' if endless else 'does not end'} by itself")
            elif endless:
                pass  # finding out why it never stops is the task
            elif n.attrs["params"].get("kind") == "modify" and started.exit_code:
                problems.append(f"exercise {eid}: a program to change must work before the change")
            elif run_checks(source, starters[eid], timeout, data)["passed"]:
                problems.append(f"exercise {eid}: the starting code already passes every check")
        earlier = n.attrs["params"].get("follows", "")
        if earlier in solutions and run_checks(source, solutions[earlier], timeout, data)["passed"]:
            problems.append(f"exercise {eid}: the solution of {earlier} already passes: nothing has changed")
        wrong = sorted((chapter_dir / "checks").glob(f"{name}_wrong_*.py"))
        if not wrong:
            problems.append(f"exercise {eid}: no known-wrong solution (checks/{name}_wrong_*.py)")
        if previous and previous.is_file():
            wrong.append(previous)
        for w in wrong:
            if run_checks(source, w.read_text(encoding="utf-8"), timeout, data)["passed"]:
                shown = w.relative_to(chapter_dir.parent).as_posix()
                problems.append(f"exercise {eid}: the known-wrong solution {shown} passes every check")
        return problems

    with ThreadPoolExecutor(max_workers=2) as pool:  # each of them starts up to mutants.WORKERS programs
        problems = [p for found in pool.map(one, items) for p in found]
    ids = {str(n.attrs["params"].get("id")) for n in items}
    problems.extend(f"solves={eid} alt=: no checked exercise with this id" for eid in sorted(set(others) - ids))
    problems.extend(f"checks/{mutants.FILE}: no checked program {pid!r}" for pid in sorted(set(known) - ids))
    return problems


def offline_excerpt_problem(offline: str, excerpt: str) -> str | None:
    """Check an excerpt against documentation installed with Python itself.

    ``pydoc:<topic>`` names a topic of the Language Reference as shipped in
    ``pydoc_data`` (what ``help("<topic>")`` shows); ``builtin:<name>`` is the
    docstring of a built-in or of its method, e.g. ``builtin:str.find`` (what
    ``help(<name>)`` shows). The check needs no network and no judgement: the
    excerpt must occur in that text, whitespace aside.
    """
    kind, _, name = offline.partition(":")
    if kind == "pydoc":
        import pydoc_data.topics

        text = pydoc_data.topics.topics.get(name)
        if text is None:
            return f"pydoc has no topic {name!r}"
        where = f"pydoc topic {name!r}"
    elif kind == "builtin":
        import builtins

        obj: Any = builtins
        for part in name.split("."):  # str.find: a method of a built-in type
            obj = getattr(obj, part, None)
        text = getattr(obj, "__doc__", None) if obj is not None else None
        if not text:
            return f"no built-in {name!r} with a docstring"
        where = f"the docstring of {name}()"
    else:
        return f"unknown offline source {offline!r} (supported: pydoc:<topic>, builtin:<name>)"
    if " ".join(excerpt.split()) not in " ".join(text.split()):
        return f"the excerpt does not occur in {where} of Python {platform.python_version()}"
    return None


def check_evidence(
    claims: dict[str, Any],
    runs: list[ExampleRun],
    chapter_dir: Path,
    repo_root: Path,
    repos: dict[str, Path] | None = None,
) -> dict[str, list[str]]:
    """Problems per claim id. A claim passes when it has no problems and at least
    one AI-independent piece of evidence that was confirmed here."""
    repos = repos or {}
    by_id = {r.id: r for r in runs if r.id}
    out: dict[str, list[str]] = {}
    for cid, claim in claims.items():
        problems: list[str] = []
        confirmed = 0
        for ev in claim.get("evidence") or []:
            kind = ev.get("type") if isinstance(ev, dict) else None
            if kind == "run":
                r = by_id.get(str(ev.get("example")))
                if r is None:
                    problems.append(f"run evidence names unknown example {ev.get('example')!r}")
                elif not r.passed:
                    problems.append(f"run evidence: example {r.id} did not pass")
                elif ev.get("output_sha256") and ev["output_sha256"] != r.stdout_sha256:
                    problems.append(f"run evidence: example {r.id} output hash changed")
                else:
                    confirmed += 1
            elif kind == "code":
                root = repos.get(str(ev["repo"])) if ev.get("repo") else repo_root
                if root is None:
                    problems.append(f"code evidence: repo {ev.get('repo')!r} is not in the local config [repos]")
                    continue
                try:
                    snip = coderef.resolve(root, str(ev.get("path")), ev.get("symbol"), ev.get("lines"))
                except coderef.CodeRefError as exc:
                    problems.append(f"code evidence: {exc}")
                else:
                    if snip.sha256 != ev.get("sha256"):
                        problems.append(f"code evidence: {snip.path} changed (sha256 {snip.sha256})")
                    else:
                        confirmed += 1
            elif kind == "external-data":
                path = chapter_dir / str(ev.get("path", ""))
                if not ev.get("path") or not path.is_file():
                    problems.append(f"external-data: file not found: {ev.get('path')}")
                elif hashlib.sha256(path.read_bytes()).hexdigest() != ev.get("sha256"):
                    problems.append(f"external-data: {ev.get('path')} does not match its sha256")
                else:
                    confirmed += 1
            elif kind == "hand":
                if ev.get("by") and ev.get("checked"):
                    confirmed += 1
                else:
                    problems.append("hand evidence needs by= and checked=")
            elif kind == "external-doc":
                excerpt = str(ev.get("excerpt") or "")
                offline = str(ev.get("offline") or "")
                if offline:
                    problem = offline_excerpt_problem(offline, excerpt)
                    if problem:
                        problems.append(f"external-doc: {problem}")
                        continue
                if excerpt and hashlib.sha256(excerpt.encode("utf-8")).hexdigest() == ev.get("excerpt_sha256"):
                    confirmed += 1  # the standard check reports the details otherwise
        if not confirmed:
            problems.append("no AI-independent evidence confirmed by this run")
        out[cid] = problems
    return out


def verify(
    chapter: registry.Chapter,
    chapter_dir: Path,
    reg: registry.Registry,
    repo_root: Path,
    timeout: float,
    repos: dict[str, Path] | None = None,
) -> QAResult:
    text = (chapter_dir / "chapter.md").read_text(encoding="utf-8")
    parsed = parse_chapter(text)
    ctx = Context(
        repo_root=repo_root,
        casebook=repo_root / "content" / "packs" / "T" / "cases",
        registry=reg,
        repos=dict(repos or {}),
    )
    problems = validate_chapter(parsed, chapter.id, chapter_dir, ctx, chapter)
    errors = [str(p) for p in problems if p.severity == "error" and "standard [" not in p.message]

    nodes = parsed.body.walk()
    runs = run_examples(nodes, timeout, chapter_dir) + run_terminals(nodes, chapter_dir)
    claim_errors: list[str] = []
    claims = load_claims(chapter_dir, lambda *a: claim_errors.append(str(a[-1])))
    evidence = check_evidence(claims or {}, runs, chapter_dir, repo_root, repos)
    syl = syllabus.load(repo_root / "content", reg)
    rep = standard.check(parsed, chapter, reg, chapter_dir, load_glossary(chapter_dir.parent), claims, syl)

    reasons: dict[str, list[str]] = {d: [] for d in sorted(DECIDES)}
    if parsed.meta.get("standard") != 2:
        for d in standard.DIMENSIONS:
            reasons[d].append("chapter does not declare standard: 2 (ADR 0012)")
    for d, rs in rep.unmet().items():
        reasons[d].extend(rs)
    for r in runs:
        if not r.passed:
            reasons["code_examples"].append(f"example {r.id or '(no id)'} at line {r.line}: {r.problem}")
    reasons["code_examples"].extend(check_trace_tables(nodes, chapter_dir))
    reasons["exercises"].extend(check_exercises(nodes, chapter_dir, timeout))
    for cid, ps in evidence.items():
        reasons["source_verification"].extend(f"claim {cid}: {p}" for p in ps)
    reasons["source_verification"].extend(claim_errors)
    reasons["output_word"].extend(check_word_output(chapter, chapter_dir, repo_root, repos))
    if errors:
        reasons["qa_report"].append(f"{len(errors)} content error(s)")

    chash = registry.content_hash(chapter_dir)
    known = {d.id for d in reg.dimensions}
    dims = {
        d: {
            "state": "failed" if rs else "done",
            "content_hash": chash,
            **({"reasons": rs} if rs else {}),
            **({"exempt": rep.exempt[d]} if d in rep.exempt else {}),
        }
        for d, rs in reasons.items()
        if d in known
    }
    return QAResult(chapter.id, chash, runs, dims, errors)


def check_word_output(
    chapter: registry.Chapter, chapter_dir: Path, repo_root: Path, repos: dict[str, Path] | None = None
) -> list[str]:
    """Export the chapter as the app does, and check that the document holds all of it."""
    from stacklab.config import Config
    from stacklab.export.docx import export_chapter, verify_document
    from stacklab.server.content import Library

    cfg = Config(
        repo_root=repo_root, config_file=None, pack_roots={chapter.pack: chapter_dir.parent}, repos=dict(repos or {})
    )
    data = Library.load(repo_root, cfg).chapter(chapter.id)
    if data is None:
        return ["the chapter could not be loaded for export"]
    try:
        blob = export_chapter(data, chapter_dir)
    except Exception as exc:
        return [f"Word export failed: {type(exc).__name__}: {exc}"]
    return verify_document(data, chapter_dir, blob)


def write(result: QAResult, chapter_dir: Path) -> Path:
    qa = chapter_dir / "qa"
    qa.mkdir(exist_ok=True)
    env = {"python": platform.python_version(), "implementation": platform.python_implementation(), "os": sys.platform}
    status = {
        "schema": SCHEMA,
        "chapter": result.chapter,
        "content_hash": result.content_hash,
        "checked": datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "environment": env,
        "dimensions": result.dimensions,
    }
    (qa / "status.json").write_text(json.dumps(status, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    runs = [{k: v for k, v in asdict(r).items() if k != "stdout"} for r in result.examples]
    (qa / "runs.json").write_text(json.dumps({"schema": SCHEMA, "runs": runs}, indent=2) + "\n", encoding="utf-8")
    return qa / "status.json"


def format_report(result: QAResult) -> list[str]:
    lines = [f"qa {result.chapter}: content_hash {result.content_hash[:12]}"]
    passed = sum(r.passed for r in result.examples)
    lines.append(f"  examples: {passed}/{len(result.examples)} passed")
    for e in result.content_errors:
        lines.append(f"  content error: {e}")
    for d, entry in sorted(result.dimensions.items()):
        mark = "done" if entry["state"] == "done" else "FAILED"
        lines.append(f"  {d}: {mark}" + (f" (exempt: {entry['exempt']})" if "exempt" in entry else ""))
        lines.extend(f"    - {r}" for r in entry.get("reasons", []))
    lines.append(f"qa {result.chapter}: {'OK' if result.ok else 'FAILED'}")
    return lines
