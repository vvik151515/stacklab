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
import time
from collections.abc import Mapping
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from itertools import product
from pathlib import Path
from typing import Any

from stacklab import registry
from stacklab.core import files, knobs, standard, syllabus
from stacklab.core.parse import Node, parse_chapter
from stacklab.core.validate import Context, load_claims, load_glossary, validate_chapter
from stacklab.lab import sandbox, table, terminal
from stacklab.qa.evidence import check_evidence
from stacklab.qa.examples import ExampleRun
from stacklab.qa.exercises import check_exercises

Files = Mapping[str, str | bytes]

SCHEMA = 1
DEFAULT_TIMEOUT = 10.0
# Dimensions this step decides. The others need their own evidence.
DECIDES = frozenset(standard.DIMENSIONS) | {"qa_report", "output_word"}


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
    evidence = check_evidence(claims or {}, {r.id: r for r in runs if r.id}, chapter_dir, repo_root, repos)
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
