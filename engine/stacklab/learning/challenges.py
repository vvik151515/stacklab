"""Challenges: problems that combine several chapters and do not say which method they need (ADR 0025).

A challenge is a file in ``<pack>/challenges/``, in the format of a situation
(``stacklab.learning.situations``) with three steps of help (``HELP``). It is a whole
program that reads input and prints. The task tells what is needed, never how.

Before writing code the learner makes trials of their own: an input, and the
output they expect. The reference solution tells whether the expectation is
right, which shows whether the problem was understood. The known mistakes tell
what the trials are worth: a good set of trials would catch them.

A challenge is no evidence for single objectives. When a problem with many
parts fails, nothing tells which piece of knowledge was missing. What is
counted is whether the learner solved it alone, with help, or not.
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from stacklab import registry
from stacklab.core import constructs
from stacklab.core.parse import parse_chapter
from stacklab.learning import situations
from stacklab.learning.situations import Attempt, Situation

FOLDER = "challenges"
PREFIX = "osszetett"  # event items: osszetett:<challenge>:<seed>
MIN_CHAPTERS = 3
MIN_MISTAKES = 3
HELP_STEPS = 3
MIN_TRIALS = 2  # before the editor opens; the learner may skip them

# Words that give the method away. A reader still has to look at the task: no list can be complete.
CUES = re.compile(
    r"szótár|halmaz|tuple|ciklus|függvény|elágazás|változó|maradék|egészoszt|szeletel|index|f-string|\w+\(\)|\bif\b|\bfor\b",
    re.IGNORECASE,
)
SIGNS = "Miről ismerhető fel"  # the explanation says how to recognise such a problem next time

# What the comparison after the solution names. Basic things, such as numbers and assignment, tell nothing.
TOOLS = (
    ("elágazás", {"if", "ifexp"}),
    ("while ciklus", {"while"}),
    ("for ciklus", {"for"}),
    ("saját függvény", {"def"}),
    ("lista", {"list", "comprehension", "bi:list", "meth:split", "bi:sorted"}),
    ("tuple", {"tuple"}),
    ("szótár", {"dict", "bi:dict", "mod:collections"}),
    ("halmaz", {"set", "bi:set"}),
    ("rendezés", {"bi:sorted", "meth:sort"}),
    ("szeletelés", {"slice"}),
    ("egészosztás vagy maradék", {"floordiv-mod"}),
    ("bitművelet", {"bitwise"}),
)


@dataclass(frozen=True)
class Trial:
    """An input the learner made up, the output they expected, and what the reference solution says about it."""

    stdin: str
    expected: str
    verdict: str  # right, wrong, undefined (the task says nothing about such an input)
    catches: tuple[int, ...] = ()  # the known mistakes that print something else on it


@dataclass
class Record:
    """How one drawn variant went."""

    attempt: Attempt
    hints: int = 0
    trials: list[Trial] = field(default_factory=list)

    @property
    def result(self) -> str:
        """``open``, ``alone``, ``helped`` or ``revealed``."""
        if self.attempt.outcome != "solved":
            return self.attempt.outcome
        return "helped" if self.hints else "alone"


def find(pack_roots: dict[str, Path]) -> dict[str, Situation]:
    return situations.find(pack_roots, FOLDER)


def item_id(cid: str, seed: int) -> str:
    return situations.item_id(cid, seed, PREFIX)


def chapters(c: Situation) -> set[str]:
    """The chapters whose knowledge the challenge combines."""
    return {o.partition(".")[0] for o in c.objectives}


def records(events: Sequence[dict[str, Any]]) -> list[Record]:
    """The drawn variants in the order they were started. Help and trials after the outcome change nothing."""
    out = {item_id(a.situation, a.seed): Record(a, trials=[]) for a in situations.attempts(events, PREFIX)}
    settled: set[str] = set()
    for e in events:
        r, data = out.get(e["item"]), e["payload"]
        if r is None or e["item"] in settled:
            continue
        if e["kind"] == "hint":
            r.hints = max(r.hints, int(data.get("level", 1)))
        elif e["kind"] == "trial":
            t = Trial(data["stdin"], data["expected"], data["verdict"], tuple(data.get("catches", ())))
            r.trials = [*(x for x in r.trials if x.stdin != t.stdin), t]
        elif e["kind"] == "reveal" or (e["kind"] == "check" and data.get("passed")):
            settled.add(e["item"])
    return list(out.values())


def public(c: Situation, seed: int, hints: int) -> dict[str, Any]:
    """What the learner sees while working: the task, one example, and the help asked for so far."""
    v = situations.variant(c.file, seed)
    first = v["cases"][0]
    return {
        "id": c.id,
        "seed": seed,
        "item": item_id(c.id, seed),
        "chapter": c.chapter,
        "title": c.title,
        "body": parse_chapter(v["task"]).body.to_dict(),
        "example": {"stdin": first["stdin"], "output": first["expected"]["out"]},
        "help": [parse_chapter(h).body.to_dict() for h in v["help"][:hints]],
        "help_steps": len(v["help"]),
        "mistakes": len(v["mistakes"]),
    }


def ended(stdin: str) -> str:
    """The input with an empty line at its end: a forgotten closing line is no misunderstanding."""
    return stdin.rstrip("\n") + "\n\n"


def try_out(c: Situation, seed: int, stdin: str, expected: str) -> dict[str, Any]:
    """Does the learner's trial agree with the task? The right output is not told, only whether theirs is right."""
    v = situations.variant(c.file, seed)
    if _lines(stdin) == _lines(v["cases"][0]["stdin"]):
        return {"verdict": "example", "catches": []}
    programs = [v["solution"], *(m["program"] for m in v["mistakes"])]
    job = {"mode": "each", "programs": programs, "case": {"stdin": ended(stdin)}}
    got, _ = situations.run_job(job, 10)
    if got is None or got[0]["error"]:
        return {"verdict": "undefined", "catches": []}
    mine = {"out": expected, "value": None, "error": None}
    if situations.same(got[0], mine):
        return {"verdict": "right", "catches": [k for k, g in enumerate(got[1:]) if not situations.same(got[0], g)]}
    return {"verdict": "almost" if situations.alike(got[0]["out"], expected) else "wrong", "catches": []}


def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if line.strip()]


def run_trials(program: str, trials: Iterable[Trial]) -> list[dict[str, Any]]:
    """The learner's program on the learner's own trials."""
    trials = [t for t in trials if t.verdict == "right"]
    if not trials:
        return []
    got, run = situations.run_job(
        {"mode": "run", "program": program, "cases": [{"stdin": ended(t.stdin)} for t in trials]}, 10
    )
    if got is None:
        kind = "Timeout" if run.timed_out else "HarnessError"
        got = [{"out": "", "value": None, "error": {"type": kind, "message": "", "line": None}}] * len(trials)
    return [
        {
            "stdin": t.stdin,
            "expected": t.expected,
            "passed": situations.same({"out": t.expected, "value": None, "error": None}, g),
            "actual": g["out"],
            "error": g["error"],
        }
        for t, g in zip(trials, got, strict=True)
    ]


def tools(program: str) -> list[str]:
    try:
        used = constructs.used(program)
    except SyntaxError:
        return []
    return [name for name, ids in TOOLS if ids & used]


def review(c: Situation, seed: int, program: str, trials: Iterable[Trial]) -> dict[str, Any]:
    """After the outcome: the solution, the tools of both programs, and what the learner's trials would have caught."""
    v = situations.variant(c.file, seed)
    caught = {k for t in trials if t.verdict == "right" for k in t.catches}
    return {
        "code": v["solution"],
        "why": parse_chapter(v["why"]).body.to_dict(),
        "tools": tools(v["solution"]),
        "own_tools": tools(program),
        "mistakes": [{"why": m["why"], "caught": k in caught} for k, m in enumerate(v["mistakes"])],
    }


# --- quality check --------------------------------------------------------------------


def _unfair(v: dict[str, Any]) -> list[str]:
    out = []
    joined = {o.partition(".")[0] for o in v["objectives"]}
    if len(joined) < MIN_CHAPTERS:
        out.append(f"combines {len(joined)} chapter(s); at least {MIN_CHAPTERS} are required")
    told = sorted({m.group().lower() for m in CUES.finditer(v["title"] + "\n" + v["task"])})
    if told:
        out.append(f"the task gives the method away: {', '.join(told)}")
    if v["kind"] != "program" or v["starter"].strip():
        out.append("a challenge starts from an empty editor")
    if any(set(c) != {"stdin", "expected"} for c in v["cases"]):
        out.append("a challenge is a whole program: each case is an input, without calls or starting values")
    if len(v["mistakes"]) < MIN_MISTAKES:
        out.append(f"{len(v['mistakes'])} known mistake(s); at least {MIN_MISTAKES} are required")
    if len(v["help"]) != HELP_STEPS:
        out.append(f"{len(v['help'])} step(s) of help; {HELP_STEPS} are required")
    if SIGNS not in v["why"]:
        out.append(f'the explanation does not say how to recognise such a problem ("{SIGNS}")')
    return out


def problems(
    reg: registry.Registry, pack_roots: dict[str, Path], content_root: Path, seeds: int = 4, only: str = ""
) -> list[str]:
    return situations.problems(reg, pack_roots, content_root, seeds, FOLDER, _unfair, only)
