"""The code lab: running, stepping and checking the learner's programs."""

from __future__ import annotations

import textwrap
from pathlib import Path
from typing import Annotated, Any

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from stacklab.core import files
from stacklab.lab import checks, errors, folder, sandbox, table, trace
from stacklab.learning import planning, puzzle
from stacklab.server.bodies import MAX_CODE, CodeIn
from stacklab.server.context import Context, Ctx, Learner, Me, there

router = APIRouter()


class FileIn(BaseModel):
    name: str = Field(max_length=100)
    text: str = Field(max_length=50_000)
    encoding: str = Field(default="utf-8", max_length=20)
    newline: str = Field(default="lf", max_length=4)


class RunIn(BaseModel):
    code: str = Field(max_length=MAX_CODE)
    stdin: str = Field(default="", max_length=10_000)
    chapter: str | None = None
    data: str | None = Field(default=None, max_length=500)  # the example's data= parameter
    files: list[FileIn] = Field(default_factory=list, max_length=12)


class CaseIn(BaseModel):
    """A test case of a chapter's task: keyboard input, starting values by name, or a call (ADR 0032)."""

    stdin: str = Field(default="", max_length=4000)
    values: dict[str, str] = Field(default_factory=dict, max_length=20)
    call: str = Field(default="", max_length=1000)
    expected: str = Field(default="", max_length=4000)  # what is printed, or the value of the call
    # only for a task with files: their texts (``None``: not there), what the program leaves in the ones it writes,
    # and the parts the learner said nothing about
    files: dict[str, Annotated[str, Field(max_length=4000)] | None] = Field(default_factory=dict, max_length=12)
    written: dict[str, Annotated[str, Field(max_length=4000)]] = Field(default_factory=dict, max_length=12)
    unsaid: list[Annotated[str, Field(max_length=100)]] = Field(default_factory=list, max_length=12)

    def said(self) -> dict[str, str]:
        return {planning.SCREEN: self.expected, **self.written}

    def label(self) -> str:
        if self.files:
            typed = [self.stdin.strip()] if self.stdin.strip() else []
            texts = [
                f"{k}: nincs ott" if v is None else f"{k}:\n{v.strip() or '(üres)'}" for k, v in self.files.items()
            ]
            return "\n\n".join(typed + texts)
        return self.call or self.stdin or ", ".join(f"{k} = {v}" for k, v in self.values.items())


class CasesIn(BaseModel):
    code: str = Field(max_length=MAX_CODE)
    trials: list[CaseIn] = Field(max_length=20)


class PieceIn(BaseModel):
    text: str = Field(max_length=MAX_CODE)
    depth: int = Field(ge=0, le=12)


class PuzzleIn(BaseModel):
    placed: list[PieceIn] = Field(max_length=60)
    data: str | None = Field(default=None, max_length=200)


class TableIn(BaseModel):
    rows: list[list[Annotated[str, Field(max_length=200)]]] = Field(max_length=40)


# --- the files next to a program ---------------------------------------------------


def _data_files(ctx: Context, cid: str | None, spec: str | None, item: str = "") -> dict[str, str | bytes]:
    """The files of the chapter that belong next to a program; ``item`` is the task its ``file`` blocks are for."""
    if not spec and not item:
        return {}
    src = there(ctx.library.sources().get(cid or ""), f"no chapter {cid}")
    try:
        return {**sandbox.chapter_data(src.dir, spec), **ctx.library.files(src, item)}
    except ValueError as exc:
        raise HTTPException(422, str(exc)) from exc


def _beside(ctx: Context, body: RunIn) -> dict[str, str | bytes]:
    """The learner may have rewritten the files shown next to the program, so they come with the request."""
    try:
        own = {f.name: files.encode(f.text, f.encoding, f.newline) for f in body.files if files.safe(f.name)}
    except ValueError as exc:
        raise HTTPException(422, f"Ezt a fájlt így nem lehet elmenteni: {exc}") from exc
    return {**_data_files(ctx, body.chapter, body.data), **own}


# --- running and stepping ----------------------------------------------------------


@router.post("/api/run")
def run(ctx: Ctx, body: RunIn) -> dict[str, Any]:
    r = sandbox.run_code(body.code, timeout=5.0, stdin=body.stdin, data=_beside(ctx, body))
    explanation = errors.explain_type("Timeout") if r.timed_out else errors.explain_stderr(r.stderr)
    return {
        "exit_code": r.exit_code,
        "timed_out": r.timed_out,
        "stdout": r.stdout,
        "stderr": r.stderr.replace(str(Path.cwd()), "."),
        "seconds": round(r.seconds, 3),
        "written": r.written,
        "explanation": explanation,
    }


@router.post("/api/trace")
def trace_code(ctx: Ctx, body: RunIn) -> dict[str, Any]:
    data = trace.trace(body.code, stdin=body.stdin, files=_beside(ctx, body))
    del data["steps"]  # the page shows the views made from them
    return data


# --- the learner's own test cases --------------------------------------------------


def _task(ctx: Context, cid: str, exercise: str) -> tuple[dict[str, Any], str, list[str]]:
    return there(ctx.library.planning_task(cid, exercise), f"no test cases for {cid}/{exercise}")


def _case_of(shape: dict[str, Any], c: CaseIn) -> dict[str, Any]:
    try:
        if not any(text.strip() for text in c.said().values()):
            raise ValueError("írd be, minek kell történnie")
        return planning.case_of(shape, c.stdin, c.values, c.call, c.files)
    except ValueError as exc:
        raise HTTPException(422, str(exc)) from exc


@router.post("/api/plan/{cid}/{exercise}/trial")
def plan_trial(ctx: Ctx, cid: str, exercise: str, body: CaseIn) -> dict[str, Any]:
    """Is the output the learner expects for their own case right? The right one is not told."""
    shape, reference, wrong = _task(ctx, cid, exercise)
    case = _case_of(shape, body)
    if "files" in shape:
        return planning.try_files(shape, reference, wrong, case, body.said())
    return planning.try_out(shape, reference, wrong, case, body.expected)


@router.post("/api/plan/{cid}/{exercise}/run")
def plan_run(ctx: Ctx, cid: str, exercise: str, body: CasesIn) -> list[dict[str, Any]]:
    """The learner's program on the learner's own cases; it does not count as a check."""
    shape, _, _ = _task(ctx, cid, exercise)
    trials = [
        {"case": _case_of(shape, c), "label": c.label(), "expected": c.expected, "said": c.said(), "unsaid": c.unsaid}
        for c in body.trials
    ]
    if "files" in shape:
        return planning.run_own_files(shape, body.code, trials)
    return planning.run_own(body.code, trials)


# --- checking ----------------------------------------------------------------------


@router.post("/api/check/{cid}/{exercise}")
def check(ctx: Ctx, me: Me, cid: str, exercise: str, body: CodeIn) -> dict[str, Any]:
    source = there(ctx.library.check_source(cid, exercise), f"no automatic check for {cid}/{exercise}")
    if ctx.library.exercise(cid, exercise)[1].get("place") == "folder":
        try:
            result = folder.run_checks(source, folder.learner_path(body.code))
        except folder.FolderError as exc:
            raise HTTPException(422, str(exc)) from exc
    else:
        result = checks.run_checks(source, body.code, data=_data_files(ctx, cid, body.data, exercise))
    work = {"work": result.pop("work")} if "work" in result else {}
    me.add_event(cid, exercise, "check", {"passed": result["passed"], "failed": failed_checks(result), **work})
    return result


@router.post("/api/rebuild/{cid}/{exercise}")
def rebuild(ctx: Ctx, learner: Learner, me: Me, cid: str, exercise: str, body: CodeIn) -> dict[str, Any]:
    """A solved exercise written again: checked the same way, but no evidence for a level (ADR 0026)."""
    source = ctx.library.check_source(cid, exercise)
    if source is None or not learner.solved(cid, exercise):
        raise HTTPException(404, "csak korábban megoldott feladat írható újra")
    result = checks.run_checks(source, body.code, data=_data_files(ctx, cid, body.data, exercise))
    me.add_event(cid, exercise, "rebuild", {"passed": result["passed"], "failed": failed_checks(result)})
    return result


@router.post("/api/table/{cid}/{tid}")
def table_check(ctx: Ctx, cid: str, tid: str, body: TableIn) -> dict[str, Any]:
    """The values a learner expects, against a real run of the example. The right ones are not told."""
    return table.judge(there(ctx.library.trace_table(cid, tid))[1], body.rows)


def failed_checks(result: dict[str, Any]) -> list[str]:
    """What the learner's list of mistakes says about a failed check: the titles, or the error that stopped it."""
    if result.get("load_error"):
        return [str(result["load_error"].get("type"))]
    return [str(c.get("title", ""))[:200] for c in result["checks"] if not c["passed"]][:5]


# --- help and preparation ----------------------------------------------------------


@router.get("/api/puzzle/{cid}/{exercise}")
def puzzle_pieces(ctx: Ctx, cid: str, exercise: str) -> dict[str, Any]:
    return there(ctx.library.puzzle(cid, exercise))[1]


@router.post("/api/puzzle/{cid}/{exercise}")
def puzzle_check(ctx: Ctx, cid: str, exercise: str, body: PuzzleIn) -> dict[str, Any]:
    """The checks of the task on what was put together. It is help, so it does not count as an attempt."""
    reference, made = there(ctx.library.puzzle(cid, exercise))
    source = there(ctx.library.check_source(cid, exercise))
    parts = [textwrap.indent(x.text, "    " * x.depth) for x in body.placed]
    program = "\n".join(t for t in (made["before"], *parts, made["after"]) if t) + "\n"
    result = checks.run_checks(source, program, data=_data_files(ctx, cid, body.data, exercise))
    return {"result": result, "right": puzzle.right_so_far(reference, made["before"], parts)}


@router.post("/api/folder/{cid}/{exercise}")
def folder_start(ctx: Ctx, cid: str, exercise: str, body: CodeIn) -> dict[str, str]:
    """Make the starting folder of an exercise where the learner asked for it (ADR 0029)."""
    script = there(ctx.library.start_script(cid, exercise), f"no starting folder for {cid}/{exercise}")
    try:
        return {"folder": str(folder.create_start(script, body.code))}
    except (folder.FolderError, OSError) as exc:
        raise HTTPException(422, str(exc)) from exc
