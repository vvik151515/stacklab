"""New situations: practical problems the learner has not seen, drawn from the content packs (ADR 0017).

A situation is a file in ``<pack>/situations/``. It holds a task text, a
reference solution, typical mistakes, and a function that draws the variable
parts from a seed. The seed makes every variant repeatable: the same number
gives the same task, so an unfinished one can be continued later.

The learner's program is judged by what it prints. It runs on several inputs,
of which the task shows only the first, and its output is compared with that
of the reference solution. If it prints exactly what one of the known mistakes
prints, the learner is told which mistake that is.

In a reading task (``KIND = "read"``, ADR 0024) it is the other way round: the
learner sees a program and writes down what it prints. Only the first answer
counts, because the right one is shown right after it.
"""

from __future__ import annotations

import ast
import contextlib
import json
import re
from collections.abc import Callable, Collection, Iterable
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any

from stacklab import registry
from stacklab.core import constructs, syllabus
from stacklab.core.parse import parse_chapter
from stacklab.lab import errors, sandbox
from stacklab.learning import assess
from stacklab.learning.recall import local_day

HARNESS = (Path(__file__).parents[1] / "lab" / "_situation.py").read_text(encoding="utf-8")
FOLDER = "situations"
PREFIX = "helyzet"  # event items: helyzet:<situation>:<seed>
MIN_CASES = 4
MIN_MISTAKES = 2
MAX_SEED = 10**6
REPAIR_DAYS = assess.REPAIR_DAYS


class SituationError(ValueError):
    pass


@dataclass(frozen=True)
class Situation:
    id: str
    file: Path
    chapter: str
    objectives: tuple[str, ...]  # "P2.o3": the objective of the chapter that teaches it
    title: str
    reads: bool = False  # the learner tells what a program prints; nothing is written


def run_job(job: dict[str, Any], timeout: float) -> tuple[Any, sandbox.RunResult]:
    """One job of ``lab/_situation.py``; ``None`` if it gave no result."""
    return _run({"job.json": json.dumps(job, ensure_ascii=False)}, timeout)


def _run(files: dict[str, str], timeout: float) -> tuple[Any, sandbox.RunResult]:
    run = sandbox.run_files({**files, "harness.py": HARNESS}, "harness.py", timeout)
    try:
        return json.loads(run.stdout.strip().splitlines()[-1]), run
    except (json.JSONDecodeError, IndexError):
        return None, run


@lru_cache(maxsize=8192)
def _make(file: Path, mtime: int, seed: int) -> dict[str, Any]:
    job = json.dumps({"mode": "make", "seed": seed})
    made, run = _run({"situation.py": file.read_text(encoding="utf-8"), "job.json": job}, 20)
    if made is None:
        last = (run.stderr.strip().splitlines() or [f"no output (exit code {run.exit_code})"])[-1]
        raise SituationError(f"{file.name}, seed {seed}: {last}")
    return dict(made)


def variant(file: Path, seed: int) -> dict[str, Any]:
    """The task, solution, cases and known mistakes of one seed."""
    return _make(file, file.stat().st_mtime_ns, seed)


@lru_cache(maxsize=512)
def _heading(file: Path, mtime: int) -> dict[str, str]:
    """TITLE, CHAPTER, OBJECTIVES and KIND, read without running the file: a list of all situations must be cheap."""
    found: dict[str, str] = {}
    for node in ast.parse(file.read_text(encoding="utf-8")).body:
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
            found.update({t.id: node.value.value for t in node.targets if isinstance(t, ast.Name)})
    missing = [name for name in ("TITLE", "CHAPTER", "OBJECTIVES") if name not in found]
    if missing:
        raise SituationError(f"{file.name}: {', '.join(missing)} must be a plain string at the top level")
    return found


def find(pack_roots: dict[str, Path], folder: str = FOLDER) -> dict[str, Situation]:
    out: dict[str, Situation] = {}
    for root in pack_roots.values():
        for file in sorted((root / folder).glob("*.py")):
            head = _heading(file, file.stat().st_mtime_ns)
            sid = file.stem.replace("_", "-")
            out[sid] = Situation(
                sid,
                file,
                head["CHAPTER"],
                tuple(head["OBJECTIVES"].split()),
                head["TITLE"],
                head.get("KIND") == "read",
            )
    return out


def public(s: Situation, seed: int) -> dict[str, Any]:
    """What the learner sees before solving it: no solution, and only the first case."""
    v = variant(s.file, seed)
    first = v["cases"][0]
    read = v["kind"] == "read"
    return {
        "id": s.id,
        "seed": seed,
        "item": item_id(s.id, seed),
        "chapter": s.chapter,
        "title": s.title,
        "kind": v["kind"],
        "body": parse_chapter(v["task"]).body.to_dict(),
        "starter": v["starter"],
        "program": v["solution"] if read else None,
        "example": None  # the output is the question
        if read
        else {
            "stdin": first.get("stdin"),
            "call": first.get("call"),
            "output": first["expected"]["value"] if "call" in first else first["expected"]["out"],
            "files": first.get("files", {}),
            "encodings": first.get("encodings", {}),
            "written": first["expected"].get("files", {}),
            "stop": first["expected"].get("stop"),
        },
    }


def solution(s: Situation, seed: int) -> dict[str, Any]:
    v = variant(s.file, seed)
    output = v["cases"][0]["expected"]["out"] if v["kind"] == "read" else None
    return {"code": v["solution"], "output": output, "why": parse_chapter(v["why"]).body.to_dict()}


# --- judging -------------------------------------------------------------------------


def _lines(text: str) -> list[str]:
    return [line.rstrip() for line in text.splitlines() if line.strip()]


def same(a: dict[str, Any], b: dict[str, Any]) -> bool:
    """Two results of one case. Where a function is called, only its value counts, not what the program prints."""
    if a["error"] or b["error"]:
        return False
    if a.get("value") is not None or b.get("value") is not None:
        return bool(a.get("value") == b.get("value"))
    return _lines(a["out"]) == _lines(b["out"]) and _written(a) == _written(b) and a.get("stop") == b.get("stop")


def _written(result: dict[str, Any]) -> dict[str, list[str] | None]:
    """The files a program made, changed or deleted (``None``), compared like the printed lines."""
    return {name: None if text is None else _lines(text) for name, text in result.get("files", {}).items()}


def alike(a: str, b: str) -> bool:
    def squash(t: str) -> str:
        return re.sub(r"\s+", "", t).lower()

    return squash(a) == squash(b)


def _described(case: dict[str, Any]) -> dict[str, Any]:
    return {k: case[k] for k in ("stdin", "values", "call", "files", "encodings") if k in case}


def _read_check(v: dict[str, Any], answer: str) -> dict[str, Any]:
    """The learner's answer to "what does this program print?". A slip in spaces or letter case is not an answer yet."""
    expected, given = _lines(v["cases"][0]["expected"]["out"]), _lines(answer)
    passed = given == expected
    almost = not passed and alike("\n".join(expected), "\n".join(given))
    mistake = next((m["why"] for m in v["mistakes"] if _lines(m["outputs"][0]["out"]) == given), None)
    return {
        "passed": passed,
        "right": sum(a == b for a, b in zip(expected, given, strict=False)),
        "total": len(expected),
        "failed": None,
        "mistake": None if passed or almost else mistake,
        "almost": almost,
        "settled": not almost,
    }


def check(s: Situation, seed: int, program: str, timeout: float = 10.0) -> dict[str, Any]:
    v = variant(s.file, seed)
    if v["kind"] == "read":
        return _read_check(v, program)
    asked = [_described(c) for c in v["cases"]]
    got, run = run_job({"mode": "run", "program": program, "cases": asked}, timeout)
    total = len(v["cases"])
    if got is None:
        kind = "Timeout" if run.timed_out else "HarnessError"
        return {"passed": False, "right": 0, "total": total, "failed": None, "mistake": None, "error": kind}
    ok = [same(c["expected"], g) for c, g in zip(v["cases"], got, strict=True)]
    result: dict[str, Any] = {"passed": all(ok), "right": sum(ok), "total": total, "failed": None, "mistake": None}
    if all(ok):
        return result
    k = ok.index(False)
    case, mine = v["cases"][k], got[k]
    called = "call" in case
    expected = case["expected"]["value"] if called else case["expected"]["out"]
    actual = (mine["value"] or "") if called else mine["out"]
    result["failed"] = {
        **asked[k],
        "shown": k == 0,
        "expected": expected,
        "actual": actual,
        "written": case["expected"].get("files", {}),
        "wrote": mine.get("files", {}),
        "stop": case["expected"].get("stop"),
        "stopped": mine.get("stop"),
        "error": mine["error"],
        "explanation": errors.explain_type(mine["error"]["type"], str(mine["error"].get("message") or ""))
        if mine["error"]
        else None,
        "almost": not mine["error"]
        and alike(expected, actual)
        and _written(case["expected"]) == _written(mine)
        and case["expected"].get("stop") == mine.get("stop"),
    }
    result["mistake"] = next(
        (m["why"] for m in v["mistakes"] if all(same(o, g) for o, g in zip(m["outputs"], got, strict=True))), None
    )
    if result["mistake"] is None and called and all(g["value"] == "None" for g in got) and expected != "None":
        result["mistake"] = "A függvény minden hívásra `None` értéket ad: valószínűleg hiányzik belőle a `return`."
    return result


# --- which one comes next --------------------------------------------------------------


def item_id(sid: str, seed: int, prefix: str = PREFIX) -> str:
    return f"{prefix}:{sid}:{seed}"


def parse_item(item: str, prefix: str = PREFIX) -> tuple[str, int] | None:
    parts = item.split(":")
    return (parts[1], int(parts[2])) if len(parts) == 3 and parts[0] == prefix and parts[2].isdigit() else None


@dataclass(frozen=True)
class Attempt:
    """One drawn variant and how it ended."""

    situation: str
    seed: int
    chapter: str
    new: bool  # the first variant of this situation the learner has met
    tries: int
    outcome: str  # open, solved, revealed
    ts: str  # when it was settled, or last touched
    repair: bool = False  # new data for a situation that failed before, drawn days after the solution was shown


def attempts(events: Iterable[dict[str, Any]], prefix: str = PREFIX) -> list[Attempt]:
    """The drawn variants in the order they were started."""
    state: dict[str, dict[str, Any]] = {}
    met: set[str] = set()
    shown: dict[str, str] = {}  # when the learner last saw the solution
    known: set[str] = set()  # solved at first sight, or repaired
    for e in events:
        key = parse_item(e["item"], prefix)
        if key is None:
            continue
        a = state.get(e["item"])
        if a is None:
            seen = shown.get(key[0])
            waited = seen is not None and (local_day(e["ts"]) - local_day(seen)).days >= REPAIR_DAYS
            a = state[e["item"]] = {
                "situation": key[0],
                "seed": key[1],
                "chapter": e["chapter"],
                "new": key[0] not in met,
                "tries": 0,
                "outcome": "open",
                "ts": e["ts"],
                "repair": waited and key[0] not in known,
            }
            met.add(key[0])
        if a["outcome"] != "open":
            continue
        a["ts"] = e["ts"]
        if e["kind"] == "check":
            a["tries"] += 1
            if e["payload"].get("passed"):
                a["outcome"] = "solved"
        elif e["kind"] == "reveal":
            a["outcome"] = "revealed"
        if a["outcome"] != "open":
            shown[key[0]] = e["ts"]
            if a["outcome"] == "solved" and (a["new"] or a["repair"]):
                known.add(key[0])
    return [Attempt(**a) for a in state.values()]


def choose(
    pool: Iterable[Situation],
    done: list[Attempt],
    known: dict[str, float],
    order: tuple[str, ...],
    resting: Collection[str] = (),
) -> Situation | None:
    """The situation to give now.

    One that the learner has never met comes first. Among those, one about an
    objective in ``resting`` waits: it was solved a few days ago, and a second
    story is worth more when it can show that the knowledge stayed (ADR 0031).
    Then a chapter other than that of the previous situation, so the learner
    has to recognise what is needed; then the earliest chapter, and the
    objectives that are the least certain (``known``: estimated probability
    per objective). When all have been met, the one met longest ago comes
    back with new data.
    """
    last = {a.situation: k for k, a in enumerate(done)}
    previous = done[-1].chapter if done else None
    ranked = sorted(
        pool,
        key=lambda s: (
            last.get(s.id, -1),
            all(o in resting for o in s.objectives),
            s.chapter == previous,
            order.index(s.chapter) if s.chapter in order else len(order),
            sum(known.get(o, 0.0) for o in s.objectives) / max(1, len(s.objectives)),
            s.id,
        ),
    )
    return ranked[0] if ranked else None


# --- quality check --------------------------------------------------------------------


def problems(
    reg: registry.Registry,
    pack_roots: dict[str, Path],
    content_root: Path,
    seeds: int = 4,
    folder: str = FOLDER,
    extra: Callable[[dict[str, Any]], list[str]] = lambda v: [],
    only: str = "",
) -> list[str]:
    """Everything that would make a situation unfair, for the first ``seeds`` variants of each."""
    out: list[str] = []
    syl = syllabus.load(content_root, reg)
    files = files_of(pack_roots, folder, only)
    with ThreadPoolExecutor(max_workers=4) as pool:  # each variant is a process of its own; the loop reads the cache
        list(pool.map(lambda job: _quietly(*job), [(f, s) for f in files for s in range(seeds)]))
    for file in files:
        tasks = set()
        for seed in range(seeds):
            try:
                v = variant(file, seed)
            except SituationError as exc:
                out.append(str(exc))
                break
            # the output is the answer of a reading task: a later variant must not be answered from memory
            drawn = [v["cases"]] if v["kind"] == "read" else [v["task"], v["starter"], v["cases"]]
            tasks.add(json.dumps(drawn, sort_keys=True))
            out.extend(f"{file.name}, seed {seed}: {p}" for p in _variant_problems(v, reg, pack_roots, syl) + extra(v))
        else:
            if len(tasks) < (seeds if v["kind"] != "read" else seeds // 2):
                out.append(f"{file.name}: {seeds} seeds give only {len(tasks)} different variants")
    return list(dict.fromkeys(out))


def files_of(pack_roots: dict[str, Path], folder: str = FOLDER, only: str = "") -> list[Path]:
    """The situation files, or with ``only`` those of one chapter: P1 is ``p1_*.py``, not ``p10_*.py``."""
    pattern = f"{only.lower()}_*.py" if only else "*.py"
    return [f for root in pack_roots.values() for f in sorted((root / folder).glob(pattern))]


def _quietly(file: Path, seed: int) -> None:
    with contextlib.suppress(SituationError):
        variant(file, seed)


def _variant_problems(
    v: dict[str, Any], reg: registry.Registry, pack_roots: dict[str, Path], syl: syllabus.Syllabus
) -> list[str]:
    """What is wrong with one variant: with its task, its programs, its cases, or its known mistakes."""
    if v["chapter"] not in {c.id for c in reg.chapters}:
        return [f"unknown chapter {v['chapter']}"]
    return (
        _task_problems(v, reg, pack_roots)
        + _program_problems(v, syl.available(v["chapter"], reg) | set(v["described"]))
        + _case_problems(v)
        + _mistake_problems(v)
    )


def _task_problems(v: dict[str, Any], reg: registry.Registry, pack_roots: dict[str, Path]) -> list[str]:
    cid = v["chapter"]
    quotes = "\n".join(line for line in v["task"].splitlines() if line.startswith(">"))
    out = [
        f"{new} is said to be described, but no quoted line of the task names it"
        for new in v["described"]
        if new.partition(":")[2] not in quotes
    ]
    by_id = {c.id: c for c in reg.chapters}
    usable = {cid, *reg.ancestors(cid)}
    for o in v["objectives"]:
        chapter, _, oid = o.partition(".")
        if chapter not in usable:
            out.append(f"objective {o}: {chapter} is not {cid} or one of its prerequisites")
        elif oid not in _objectives(by_id[chapter], pack_roots):
            out.append(f"objective {o} does not exist")
    if not any(o.startswith(f"{cid}.") for o in v["objectives"]):
        out.append(f"no objective of its own chapter {cid}")
    return out


def _program_problems(v: dict[str, Any], taught: set[str]) -> list[str]:
    """Every program has to be valid, and may use only what has been taught."""
    out = []
    programs = {"solution": v["solution"], "starter": v["starter"]}
    programs |= {f"mistake {k + 1}": m["program"] for k, m in enumerate(v["mistakes"])}
    for name, program in programs.items():
        try:
            foreign = sorted(constructs.used(program) - taught)
        except SyntaxError as exc:
            if name != "starter" or v["kind"] != "debug":  # finding a missing bracket is a debugging task too
                out.append(f"the {name} is not valid Python: {exc}")
            continue
        if foreign:
            out.append(f"the {name} uses what {v['chapter']} has not taught yet: {', '.join(foreign)}")
    return out


def _case_problems(v: dict[str, Any]) -> list[str]:
    out = []
    if v["kind"] == "read":
        if v["cases"] != [{"expected": v["cases"][0]["expected"]}]:
            out.append("a reading task has one case, without input: the program as shown")
    elif len(v["cases"]) < MIN_CASES:
        out.append(f"{len(v['cases'])} case(s); at least {MIN_CASES} are required")
    for k, c in enumerate(v["cases"]):
        right = c["expected"]
        visible = "call" in c or right["out"].strip() or right.get("files") or right.get("stop")
        if right["error"]:
            out.append(f"the solution fails on case {k + 1}: {right['error']}")
        elif not visible:
            out.append(f"the solution prints nothing and writes no file on case {k + 1}")
    return out


def _mistake_problems(v: dict[str, Any]) -> list[str]:
    out = []
    if len(v["mistakes"]) < MIN_MISTAKES:
        out.append(f"{len(v['mistakes'])} known mistake(s); at least {MIN_MISTAKES} are required")
    for m in v["mistakes"]:
        if all(same(c["expected"], o) for c, o in zip(v["cases"], m["outputs"], strict=True)):
            out.append(f"the cases do not catch the known mistake: {m['why']}")
    return out


def _objectives(chapter: registry.Chapter, pack_roots: dict[str, Path]) -> frozenset[str]:
    file = pack_roots.get(chapter.pack, Path()) / chapter.id / "chapter.md"
    return _objectives_in(file, file.stat().st_mtime_ns) if file.is_file() else frozenset()


@lru_cache(maxsize=512)
def _objectives_in(file: Path, mtime: int) -> frozenset[str]:
    """Kept for the unchanged file: every variant of every situation asks for them again."""
    return frozenset(
        str(o.get("id")) for o in parse_chapter(file.read_text(encoding="utf-8")).meta.get("objectives") or []
    )
