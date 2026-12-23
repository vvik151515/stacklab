"""Planning a task before writing code: is the learner's own test case right, and what is it worth? (ADR 0032)

The learner makes up an input and says what the program must print for it. The reference solution tells whether
that is right, which shows whether the task was understood. The known wrong solutions of the exercise tell what
the case is worth: a good one makes some of them fail. The right output is never told.

A task with files has cases with files: the learner rewrites them or takes them away, and says what appears on
the screen and what the program leaves in each file it writes. A part left out is not judged, only named.
"""

from __future__ import annotations

import ast
import contextlib
import json
import re
from pathlib import Path
from typing import Any

from stacklab.core import constructs, files
from stacklab.learning import situations
from stacklab.learning.challenges import ended

UNSTEADY = frozenset({"mod:random", "mod:time"})  # the same input may print something else
CLOCK = frozenset({"now", "today", "utcnow"})  # so may a program that asks for the present moment


def form(
    reference: str,
    starter: str,
    told: frozenset[str] = frozenset(),
    given: list[dict[str, str]] | None = None,
    own_words: bool = False,
) -> dict[str, Any] | None:
    """What a test case of this task consists of: keyboard input, the starting values of the program, a call of
    a function that the task names (``told``: the names in its text), or the files ``given`` next to the program.
    With ``own_words`` the task leaves the wording after a colon to the learner.

    ``None`` when a case cannot be put into a form, or the same case may give something else next time. In a program
    that draws lots, the functions that always answer the same can still be called.
    """
    try:
        tree, used = ast.parse(reference), constructs.used(reference)
    except SyntaxError:
        return None
    top = [n for n in tree.body if not isinstance(n, ast.FunctionDef | ast.ClassDef | ast.If)]
    called = {
        c.func.id for n in tree.body for c in ast.walk(n) if isinstance(c, ast.Call) and isinstance(c.func, ast.Name)
    }
    if used & UNSTEADY or any(isinstance(n, ast.Attribute) and n.attr in CLOCK for n in ast.walk(tree)):
        steady = [] if given or "input" in called or "open" in called else _steady(tree)
        asked = [f.name for f in steady if f.name in told and _gives(f)]
        return {"stdin": False, "values": {}, "call": asked} if asked else None
    if given:
        writes = written(tree)
        if writes is None:
            return None
        typed = "input" in called
        return {"stdin": typed, "values": {}, "files": given, "writes": writes, "own_words": own_words}
    if "open" in called:
        return None
    if {"input", "print"} <= called:
        return {"stdin": True, "values": {}}
    asked = [n.name for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in told and _gives(n)]
    if asked:
        return {"stdin": False, "values": {}, "call": asked}
    if "print" not in called or "input" in called:
        return None
    named = values_of(starter)
    values = {k: v for k, v in values_of(ast.unparse(ast.Module(top, []))).items() if k in named}
    return {"stdin": False, "values": values} if values else None


def written(tree: ast.Module) -> list[str] | None:
    """The files a program leaves behind, read from its text. ``None`` if a name is known only while it runs."""
    names = {
        n.targets[0].id: n.value
        for n in tree.body
        if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name)
    }

    def path(e: ast.expr | None) -> str | None:
        if isinstance(e, ast.Name):
            return path(names.get(e.id))
        if isinstance(e, ast.Call) and isinstance(e.func, ast.Name) and e.func.id == "Path" and len(e.args) == 1:
            return path(e.args[0])
        return e.value if isinstance(e, ast.Constant) and isinstance(e.value, str) else None

    made: list[str | None] = []
    moved: list[str | None] = []
    for c in (n for n in ast.walk(tree) if isinstance(n, ast.Call)):
        if isinstance(c.func, ast.Name) and c.func.id == "open":
            mode = next((k.value for k in c.keywords if k.arg == "mode"), c.args[1] if len(c.args) > 1 else None)
            if isinstance(mode, ast.Constant) and set(str(mode.value)) & set("wax+"):
                made.append(path(c.args[0]))
        elif isinstance(c.func, ast.Attribute) and c.func.attr in ("write_text", "write_bytes"):
            made.append(path(c.func.value))
        elif isinstance(c.func, ast.Attribute) and c.func.attr in ("replace", "rename") and len(c.args) == 1:
            moved.append(path(c.func.value))
            made.append(path(c.args[0]))
    if None in made or None in moved:
        return None
    return list(dict.fromkeys(m for m in made if m is not None and m not in moved))


def _steady(tree: ast.Module) -> list[ast.FunctionDef]:
    """The functions that have nothing to do with chance or the clock, not even through another name of the program."""
    functions = [n for n in tree.body if isinstance(n, ast.FunctionDef)]
    main = [n for n in tree.body if not isinstance(n, ast.FunctionDef)]
    own = set().union(*(_set_in(n) for n in main))
    shaky: set[str] = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import | ast.ImportFrom):
            home = n.module if isinstance(n, ast.ImportFrom) else None
            shaky |= {a.asname or a.name for a in n.names if f"mod:{home or a.name}" in UNSTEADY}

    def touched(part: ast.AST) -> bool:
        # a parameter may have the name of something else in the main program
        inside = _set_in(part) if isinstance(part, ast.FunctionDef) else set()
        return any(
            (isinstance(n, ast.Name) and n.id in shaky - inside) or (isinstance(n, ast.Attribute) and n.attr in CLOCK)
            for n in ast.walk(part)
        )

    before = -1
    while len(shaky) > before:
        before = len(shaky)
        for part in filter(touched, tree.body):
            names = {n.id for n in ast.walk(part) if isinstance(n, ast.Name)} & own
            shaky |= {part.name} if isinstance(part, ast.FunctionDef) else names
    return [f for f in functions if f.name not in shaky]


def _set_in(part: ast.AST) -> set[str]:
    """The names that get their value here, the parameters of a function included."""
    stored = {n.id for n in ast.walk(part) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)}
    return stored | {n.arg for n in ast.walk(part) if isinstance(n, ast.arg)}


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


def case_of(
    shape: dict[str, Any],
    stdin: str,
    values: dict[str, str],
    call: str = "",
    folder: dict[str, str | None] | None = None,
) -> dict[str, Any]:
    """The case the learner wrote down. A number stays a number: ``ValueError`` says what is wrong with it.

    ``folder``: the text of each file, ``None`` for one that is not there. A given file keeps its own encoding and
    line ends, because they may be the point of the task. A file the program writes may lie there from an earlier run.
    """
    if "files" in shape:
        case: dict[str, Any] = {"files": {}, "encodings": {}} | ({"stdin": ended(stdin)} if shape["stdin"] else {})
        given = {f["name"] for f in shape["files"]}
        earlier = [{"name": w, "encoding": "utf-8", "newline": "lf"} for w in shape["writes"] if w not in given]
        for f in shape["files"] + earlier:
            text = (folder or {}).get(f["name"])
            if text is not None:
                try:
                    data = files.encode(text, f["encoding"], f["newline"])
                except UnicodeEncodeError as exc:
                    raise ValueError(f"{f['name']}: ebben a kódolásban nincs ilyen jel: {text[exc.start]}") from exc
                case["files"][f["name"]] = data.decode(f["encoding"])
                case["encodings"][f["name"]] = f["encoding"]
        return case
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


SCREEN = ""  # the name of the screen among the parts of a result; the others are files


def try_files(
    shape: dict[str, Any], reference: str, wrong: list[str], case: dict[str, Any], said: dict[str, str]
) -> dict[str, Any]:
    """The same for a task with files. ``said``: what the learner expects on the screen and in each written file.

    ``off`` names the parts that are wrong, ``unsaid`` those the program fills and the learner left empty.
    """
    asked: dict[str, Any] = {"catches": 0, "mistakes": len(wrong), "off": [], "unsaid": []}
    if not shape["stdin"] and case == case_of(shape, "", {}, folder={f["name"]: f["text"] for f in shape["files"]}):
        return {**asked, "verdict": "example"}
    got, _ = situations.run_job({"mode": "each", "programs": [reference, *wrong], "case": case}, 10)
    if got is None or got[0]["error"]:
        return {**asked, "verdict": "undefined"}
    parts = [SCREEN, *shape["writes"]]
    differs = [p for p in parts if not _holds(shape, case, p, said.get(p, ""), got[0])]
    unsaid = [p for p in differs if not _lines(said.get(p, ""))]
    if off := [p for p in differs if p not in unsaid]:
        near = all(situations.alike(_part(got[0], p) or "", said[p]) for p in off)
        return {**asked, "verdict": "almost" if near else "wrong", "off": off}
    told = [p for p in parts if p not in unsaid]
    catches = sum(bool(g["error"]) or any(_seen(shape, g, p) != _seen(shape, got[0], p) for p in told) for g in got[1:])
    return {**asked, "verdict": "right", "catches": catches, "unsaid": unsaid}


def _part(result: dict[str, Any], part: str) -> str | None:
    """What a program put on the screen, its last message included, or into a file. ``None``: it left the file alone."""
    if part == SCREEN:
        return "\n".join((result["out"], result.get("stop", "")))
    changed = result.get("files", {})
    return (changed[part] or "") if part in changed else None


def _seen(shape: dict[str, Any], result: dict[str, Any], part: str) -> list[str] | None:
    text = _part(result, part)
    return None if text is None else _compared(shape, part, text)


def _compared(shape: dict[str, Any], part: str, text: str) -> list[str]:
    """The text as far as it counts: its lines, without the space around them. In a JSON file only the data counts,
    not how it is broken into lines, nor the order of the keys."""
    if part.endswith(".json"):
        with contextlib.suppress(ValueError):
            return [json.dumps(json.loads(text, parse_float=_whole), sort_keys=True)]
    lines = _lines(text)
    return [line.partition(":")[0] for line in lines] if part == SCREEN and shape["own_words"] else lines


def _holds(shape: dict[str, Any], case: dict[str, Any], part: str, said: str, result: dict[str, Any]) -> bool:
    """Is that what happened? A file that stayed as it was may be described by its old text, or by nothing."""
    before = _compared(shape, part, case["files"].get(part, ""))
    now, mine = _seen(shape, result, part), _compared(shape, part, said)
    if now is None:
        return mine in ([], before)
    return now == mine and (bool(mine) or not before)


def _whole(number: str) -> int | float:
    """84.0 and 84 are the same number in a JSON file."""
    value = float(number)
    return int(value) if value.is_integer() else value


def value_of(text: str) -> str:
    """The value the learner wrote, in the form Python shows it: ``[1,2]`` and ``[1, 2]`` are the same list."""
    try:
        return repr(ast.literal_eval(text.strip()))
    except (ValueError, SyntaxError, TypeError):
        return text.strip()


def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if line.strip()]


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


def run_own_files(shape: dict[str, Any], program: str, trials: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The same for a task with files; a part the learner has not described is not compared."""
    got, run = situations.run_job({"mode": "run", "program": program, "cases": [t["case"] for t in trials]}, 10)
    if got is None:
        kind = "Timeout" if run.timed_out else "HarnessError"
        got = [{"out": "", "value": None, "error": {"type": kind, "message": "", "line": None}}] * len(trials)
    rows = []
    for t, g in zip(trials, got, strict=True):
        told = [p for p in (SCREEN, *shape["writes"]) if p not in t["unsaid"]]
        bad = [p for p in told if not _holds(shape, t["case"], p, t["said"].get(p, ""), g)]
        shown = bad or told
        rows.append(
            {
                "stdin": t["label"],
                "expected": _tell({p: t["said"].get(p, "").strip() or None for p in shown}),
                "passed": not g["error"] and not bad,
                "actual": _tell({p: _part(g, p) for p in shown}),
                "error": g["error"],
            }
        )
    return rows


def _tell(parts: dict[str, str | None]) -> str:
    """The parts below each other, each file under its name."""
    out = []
    for name, text in parts.items():
        if name:
            out.append(f"{name}:\n{'(nem változik)' if text is None else text.strip() or '(üres)'}")
        else:
            out.append((text or "").strip() or "(semmi)")
    return "\n\n".join(out)


def wrong_programs(checks_dir: Path, check: str) -> list[str]:
    return [f.read_text(encoding="utf-8") for f in sorted(checks_dir.glob(f"{check}_wrong_*.py"))]
