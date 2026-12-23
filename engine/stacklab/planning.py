"""Planning a task before writing code: is the learner's own test case right, and what is it worth? (ADR 0032)

The learner makes up an input and says what the program must print for it. The reference solution tells whether
that is right, which shows whether the task was understood. The known wrong solutions of the exercise tell what
the case is worth: a good one makes some of them fail. The right output is never told.
"""

from __future__ import annotations

import ast
import re
from pathlib import Path
from typing import Any

from stacklab import situations
from stacklab.challenges import ended
from stacklab.core import constructs

UNSTEADY = frozenset({"mod:random", "mod:time", "mod:datetime"})  # the same input may print something else


def form(reference: str, starter: str, told: frozenset[str] = frozenset()) -> dict[str, Any] | None:
    """What a test case of this task consists of: keyboard input, the starting values of the program, or a call of
    a function that the task names (``told``: the names in its text).

    ``None`` when a case cannot be put into a form, or the same case may give something else next time.
    """
    try:
        tree, used = ast.parse(reference), constructs.used(reference)
    except SyntaxError:
        return None
    top = [n for n in tree.body if not isinstance(n, ast.FunctionDef | ast.ClassDef | ast.If)]
    called = {
        c.func.id for n in tree.body for c in ast.walk(n) if isinstance(c, ast.Call) and isinstance(c.func, ast.Name)
    }
    if used & UNSTEADY or "open" in called:
        return None
    if {"input", "print"} <= called:
        return {"stdin": True, "values": {}}
    asked = [n.name for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in told and _gives(n)]
    if asked:
        return {"stdin": False, "values": {}, "call": asked}
    if "print" not in called or "input" in called:
        return None
    given = values_of(starter)
    values = {k: v for k, v in values_of(ast.unparse(ast.Module(top, []))).items() if k in given}
    return {"stdin": False, "values": values} if values else None


def _gives(f: ast.FunctionDef) -> bool:
    return any(isinstance(n, ast.Return) and n.value is not None for n in ast.walk(f))


def values_of(program: str) -> dict[str, int | float | str]:
    """The names that get a plain value on a line of their own, with that value: the first one counts."""
    out: dict[str, int | float | str] = {}
    try:
        body = ast.parse(program).body
    except SyntaxError:
        return out
    for n in body:
        if not (isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name)):
            continue
        try:
            value = ast.literal_eval(n.value)
        except (ValueError, TypeError):
            continue
        name = n.targets[0].id
        plain = isinstance(value, int | float | str) and not isinstance(value, bool) and "\n" not in str(value)
        if plain and not name.isupper():  # a constant is part of the rule, not of the case
            out.setdefault(name, value)
    return out


def case_of(shape: dict[str, Any], stdin: str, values: dict[str, str], call: str = "") -> dict[str, Any]:
    """The case the learner wrote down. A number stays a number: ``ValueError`` says what is wrong with it."""
    if names := shape.get("call"):
        try:
            tree = ast.parse(call.strip(), mode="eval").body
        except SyntaxError:
            tree = None
        if not (isinstance(tree, ast.Call) and isinstance(tree.func, ast.Name) and tree.func.id in names):
            raise ValueError(f"egy hívást írj ide, például így: {names[0]}(…)")
        return {"call": call.strip()}
    if shape["stdin"]:
        return {"stdin": ended(stdin)}
    out: dict[str, int | float | str] = {}
    for name, example in shape["values"].items():
        text = values.get(name, "").strip()
        if isinstance(example, str):
            out[name] = values.get(name, "")
        elif re.fullmatch(r"-?\d+", text):
            out[name] = int(text)
        elif re.fullmatch(r"-?\d+[.,]\d+", text):
            out[name] = float(text.replace(",", "."))
        else:
            raise ValueError(f"{name}: ide számot írj")
    return {"values": out}


def try_out(
    shape: dict[str, Any], reference: str, wrong: list[str], case: dict[str, Any], expected: str
) -> dict[str, Any]:
    """``right``, ``almost`` (only spaces or the words differ), ``wrong``, or ``undefined``: the task has no answer."""
    if case.get("values") == shape["values"] and shape["values"]:
        return {"verdict": "example", "catches": 0, "mistakes": len(wrong)}
    mine: dict[str, Any] = {"out": expected, "value": None, "error": None}
    if "call" in case:
        mine = {"out": "", "value": value_of(expected), "error": None}
    got, _ = situations.run_job({"mode": "each", "programs": [reference, *wrong], "case": case}, 10)
    if got is None or got[0]["error"]:
        return {"verdict": "undefined", "catches": 0, "mistakes": len(wrong)}
    right = got[0]
    if situations.same(right, mine):
        catches = sum(not situations.same(right, g) for g in got[1:])
        return {"verdict": "right", "catches": catches, "mistakes": len(wrong)}
    if "call" in case:
        near = right["value"] in (repr(expected.strip()), repr(str(mine["value"])))  # a text without its quotes
        return {"verdict": "almost" if near else "wrong", "catches": 0, "mistakes": len(wrong)}
    near = situations.alike(right["out"], expected) or _numbers(expected) == _numbers(right["out"]) != []
    return {"verdict": "almost" if near else "wrong", "catches": 0, "mistakes": len(wrong)}


def value_of(text: str) -> str:
    """The value the learner wrote, in the form Python shows it: ``[1,2]`` and ``[1, 2]`` are the same list."""
    try:
        return repr(ast.literal_eval(text.strip()))
    except (ValueError, SyntaxError, TypeError):
        return text.strip()


def _numbers(text: str) -> list[str]:
    return re.findall(r"-?\d+(?:[.,]\d+)?", text)


def run_own(program: str, trials: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The learner's program on the learner's own cases."""
    got, run = situations.run_job({"mode": "run", "program": program, "cases": [t["case"] for t in trials]}, 10)
    if got is None:
        kind = "Timeout" if run.timed_out else "HarnessError"
        got = [{"out": "", "value": None, "error": {"type": kind, "message": "", "line": None}}] * len(trials)
    return [
        {
            "stdin": t["label"],
            "expected": t["expected"],
            "passed": situations.same(
                {
                    "out": t["expected"],
                    "value": value_of(t["expected"]) if "call" in t["case"] else None,
                    "error": None,
                },
                g,
            ),
            "actual": g["value"] or "" if "call" in t["case"] else g["out"],
            "error": g["error"],
        }
        for t, g in zip(trials, got, strict=True)
    ]


def wrong_programs(checks_dir: Path, check: str) -> list[str]:
    return [f.read_text(encoding="utf-8") for f in sorted(checks_dir.glob(f"{check}_wrong_*.py"))]
