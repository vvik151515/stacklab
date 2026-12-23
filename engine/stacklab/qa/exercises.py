"""Do the checks of the tasks tell right programs from wrong ones?

Every exercise, exam and project with ``check=`` has to

- accept its reference solution: the ``solves=<id>`` block, the thread's
  ``projects/<id>.py``, or the program in the exam's solution;
- accept every other right program: ``alt=`` blocks (ADR 0031) and
  ``checks/<check>_ok_*.py``;
- accept each of these with comments added or formatted differently;
- refuse ``checks/<check>_wrong_*.py``, the previous chapter's program, and
  the reference solution spoiled in one place (``mutants``).

The starting code must end by itself, because the learner runs it first, and
must not pass yet. In a ``kind=modify`` task it also has to run without an
error. The solution of the task that this one ``follows`` must not pass
either: the requirement has changed.
"""

from __future__ import annotations

import tempfile
from collections.abc import Mapping, Sequence
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from stacklab.core import files
from stacklab.core.parse import Node
from stacklab.lab import folder, sandbox
from stacklab.lab.checks import run_checks, stdin_of
from stacklab.qa import mutants

TASKS = ("exercise", "exam", "project")


@dataclass
class Programs:
    """The programs written in the chapter's text, by the id of their task."""

    solutions: dict[str, str] = field(default_factory=dict)
    others: dict[str, list[tuple[str, str]]] = field(default_factory=dict)  # title and text (ADR 0031)
    starters: dict[str, str] = field(default_factory=dict)

    @classmethod
    def of(cls, nodes: Sequence[Node]) -> Programs:
        found = cls()
        for n in nodes:
            if n.type == "code":
                found._add(n.attrs["lang"], n.attrs["params"], n.text or "")
        for n in nodes:
            if n.type == "directive" and n.attrs["name"] == "solution":
                program_in = [c for c in n.walk() if c.type == "code" and c.attrs["lang"] == "python"]
                if program_in:  # an exam's program is an example inside its solution
                    found.solutions.setdefault(n.attrs["params"].get("for", ""), program_in[0].text or "")
        return found

    def _add(self, lang: str, params: Mapping[str, str], text: str) -> None:
        solves = params.get("solves")
        if solves and params.get("alt"):
            self.others.setdefault(solves, []).append((f"alt={params['alt']!r}", text))
        elif solves and lang == "python":
            self.solutions[solves] = text
        if lang == "python" and params.get("starter"):
            self.starters[params["starter"]] = text


@dataclass
class Task:
    """One task with its check file, and everything the check has to judge."""

    eid: str
    name: str  # of the check file
    params: Mapping[str, str]
    source: str  # the check file itself
    data: Mapping[str, str | bytes] | None
    timeout: float
    known: mutants.Known

    def judge(self, code: str) -> dict[str, Any]:
        return run_checks(self.source, code, self.timeout, self.data)

    def passes(self, code: str) -> bool:
        return bool(self.judge(code)["passed"])

    def _accepts(self, code: str, title: str) -> tuple[bool, list[str]]:
        """A right program must pass, however it is formatted."""
        res = self.judge(code)
        if not res["passed"]:
            failed = [c["title"] for c in res["checks"] if not c["passed"]] or [str(res.get("load_error"))]
            return False, [f"{title} fails: {'; '.join(failed)}"]
        return True, [
            f"{title.removeprefix('the right solution ')} is refused when it is only written another way: {how}"
            for how, text in mutants.rewrites(code, res["stdout"]).items()
            if not self.passes(text)
        ]

    def reference_problems(self, reference: str | None) -> list[str]:
        if reference is None:
            return [f"no reference solution (python solves={self.eid})"]
        right, problems = self._accepts(reference, "the reference solution")
        return problems + (mutants.unnoticed(reference, self.passes, self.known) if right else [])

    def other_problems(self, others: Sequence[tuple[str, str]]) -> list[str]:
        return [p for title, text in others for p in self._accepts(text, f"the right solution {title}")[1]]

    def starter_problems(self, starter: str) -> list[str]:
        started = sandbox.run_code(starter, self.timeout, stdin_of(self.source), self.data)
        kind = self.params.get("kind")
        endless = kind == "debug" and self.params.get("endless") == "true"
        if started.timed_out != endless:
            return [f"the starting code {'ends' if endless else 'does not end'} by itself"]
        if endless:
            return []  # finding out why it never stops is the task
        if kind == "modify" and started.exit_code:
            return ["a program to change must work before the change"]
        return ["the starting code already passes every check"] if self.passes(starter) else []

    def wrong_problems(self, wrong: Sequence[Path], packs: Path) -> list[str]:
        return [
            f"the known-wrong solution {w.relative_to(packs).as_posix()} passes every check"
            for w in wrong
            if self.passes(w.read_text(encoding="utf-8"))
        ]


@dataclass(frozen=True)
class Setting:
    chapter_dir: Path
    timeout: float
    known: Mapping[str, mutants.Known]


def _own_program(params: Mapping[str, str], folder_of_chapter: Path) -> Path | None:
    """The program that a project thread has in a chapter."""
    file = folder_of_chapter / "projects" / f"{params.get('thread')}.py"
    return file if params.get("thread") and file.is_file() else None


def _check_task(params: Mapping[str, str], nodes: list[Node], programs: Programs, setting: Setting) -> list[str]:
    eid, name, chapter_dir = str(params.get("id")), params["check"], setting.chapter_dir
    checks_dir = chapter_dir / "checks"
    if not (checks_dir / f"{name}.py").is_file():
        return [f"checks/{name}.py not found"]
    if params.get("place") == "folder":
        return folder_problems(name, params.get("start"), chapter_dir)
    try:
        data = files.beside(nodes, chapter_dir, params)
    except ValueError as exc:
        return [str(exc)]
    source = (checks_dir / f"{name}.py").read_text(encoding="utf-8")
    task = Task(eid, name, params, source, data, setting.timeout, setting.known.get(eid, mutants.Known()))

    samples = [(f.name, f.read_text(encoding="utf-8")) for f in sorted(checks_dir.glob(f"{name}_ok_*.py"))]
    wrong = sorted(checks_dir.glob(f"{name}_wrong_*.py"))

    problems = task.reference_problems(programs.solutions.get(eid))
    problems += task.other_problems(samples + programs.others.get(eid, []))
    if eid in programs.starters:
        problems += task.starter_problems(programs.starters[eid])
    earlier = params.get("follows", "")
    if earlier in programs.solutions and task.passes(programs.solutions[earlier]):
        problems.append(f"the solution of {earlier} already passes: nothing has changed")
    if not wrong:
        problems.append(f"no known-wrong solution (checks/{name}_wrong_*.py)")
    for before in params.get("builds_on", "").split()[:1]:
        if previous := _own_program(params, chapter_dir.parent / before):
            wrong.append(previous)
    return problems + task.wrong_problems(wrong, chapter_dir.parent)


def check_exercises(nodes: list[Node], chapter_dir: Path, timeout: float) -> list[str]:
    """What is wrong with the tasks of a chapter, or rather with their checks."""
    try:
        known = mutants.accepted(chapter_dir)
    except ValueError as exc:
        return [str(exc)]
    programs = Programs.of(nodes)
    setting = Setting(chapter_dir, timeout, known)
    tasks = [
        n.attrs["params"]
        for n in nodes
        if n.type == "directive" and n.attrs["name"] in TASKS and n.attrs["params"].get("check")
    ]
    for params in tasks:
        if program := _own_program(params, chapter_dir):
            programs.solutions[str(params.get("id"))] = program.read_text(encoding="utf-8")
    with ThreadPoolExecutor(max_workers=2) as pool:  # each of them starts up to mutants.WORKERS programs
        found = list(pool.map(lambda params: _check_task(params, nodes, programs, setting), tasks))
    problems = [f"exercise {params.get('id')}: {p}" for params, ps in zip(tasks, found, strict=True) for p in ps]
    ids = {str(params.get("id")) for params in tasks}
    problems += [f"solves={eid} alt=: no checked exercise with this id" for eid in sorted(set(programs.others) - ids)]
    problems += [f"checks/{mutants.FILE}: no checked program {pid!r}" for pid in sorted(set(known) - ids)]
    return problems


def folder_problems(name: str, start: str | None, chapter_dir: Path) -> list[str]:
    """An exercise in the learner's own folder: the reference and every ``_ok_`` script must pass, the starting
    folder and every ``_wrong_`` script must not. Each script works on a fresh copy of the starting folder."""
    checks_dir = chapter_dir / "checks"
    source = (checks_dir / f"{name}.py").read_text(encoding="utf-8")
    reference = checks_dir / f"{name}_ref.py"
    if not reference.is_file():
        return [f"no reference solution (checks/{name}_ref.py)"]
    begin = chapter_dir / "start" / f"{start}.py" if start else None
    if begin and not begin.is_file():
        return [f"start/{start}.py not found"]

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
    problems = [] if wrong else [f"no known-wrong solution (checks/{name}_wrong_*.py)"]
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(failed, [*right, *wrong, None]))
    for script, reasons in zip(right, results, strict=False):
        if reasons:
            problems.append(f"the right solution {script.name} fails: {'; '.join(reasons)}")
    for script, reasons in zip(wrong, results[len(right) :], strict=False):
        if not reasons:
            problems.append(f"the known-wrong solution {script.name} passes every check")
    if not results[-1]:
        problems.append("the starting folder already passes every check")
    return problems
