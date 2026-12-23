"""A trace table the learner fills in: the values after each time a line has run (ADR 0033).

The right values are never written down by an author, they come from a real run of the example. How many rows there
are is part of the question: a loop that runs once more or less than one thinks is the most common mistake with it.
"""

from __future__ import annotations

import ast
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from stacklab.core import files
from stacklab.core.parse import Node
from stacklab.lab import trace

MAX_ROWS = 12
YES_NO = {"igaz": "True", "hamis": "False"}
NOTHING = frozenset({"", "-", "–", "nincs"})  # the name has no value yet


@dataclass(frozen=True)
class Table:
    names: tuple[str, ...]
    line: int
    first: tuple[str, ...] = ()  # the row that is given, to show how the table is meant


def parse(params: dict[str, str], code: str) -> Table:
    """``watch="i, osszeg" line=5 first="1 | 10"``. ``ValueError`` says what is wrong with it."""
    names = tuple(n.strip() for n in params.get("watch", "").split(",") if n.strip())
    if not names or not all(n.isidentifier() for n in names):
        raise ValueError("watch= needs the names of variables, with commas between them")
    text = params.get("line", "")
    if not text.isdecimal() or not 1 <= int(text) <= len(code.rstrip("\n").split("\n")):
        raise ValueError("line= must be a line of the example")
    first = tuple(c.strip() for c in params["first"].split("|")) if params.get("first") else ()
    if first and len(first) != len(names):
        raise ValueError(f"first= has {len(first)} value(s) for {len(names)} name(s)")
    return Table(names, int(text), first)


def rows(
    table: Table, code: str, stdin: str = "", files: Mapping[str, str | bytes] | None = None
) -> list[list[str | None]]:
    """What the names stand for each time the line has finished; ``None`` where a name has no value yet."""
    run = trace.trace(code, stdin=stdin, files=files)
    return [
        [v["locals"][n]["repr"] if n in v["locals"] else None for n in table.names]
        for v in run["views"]
        if v["line"] == table.line and v["phase"] != "into"
    ]


def of(n: Node, nodes: list[Node], chapter_dir: Path) -> tuple[Table, list[list[str | None]]]:
    """A ``:::trace`` element of a chapter, and the values its example really has."""
    code = [x for x in nodes if x.type == "code"]
    example = next(x for x in code if x.attrs["params"].get("id") == n.attrs["params"]["for"])
    given = [x for x in code if x.attrs["lang"] == "stdin" and x.attrs["params"].get("for") == n.attrs["params"]["for"]]
    table = parse(n.attrs["params"], example.text or "")
    beside = files.beside(nodes, chapter_dir, example.attrs["params"])
    return table, rows(table, example.text or "", (given[0].text or "") if given else "", beside)


def problem(table: Table, right: list[list[str | None]]) -> str | None:
    """Why this table would not work as a task."""
    if not 2 <= len(right) <= MAX_ROWS:
        return f"line {table.line} runs {len(right)} time(s); a table needs 2 to {MAX_ROWS} rows"
    for name, column in zip(table.names, zip(*right, strict=True), strict=True):
        if not any(column):
            return f"{name} has no value after line {table.line}"
    if table.first and not all(alike(a, b) for a, b in zip(table.first, right[0], strict=True)):
        return f"first= says {' | '.join(table.first)}, but the program has {' | '.join(map(str, right[0]))}"
    return None


def judge(right: list[list[str | None]], given: list[list[str]]) -> dict[str, Any]:
    """Which cells are right. Whether there are too few or too many rows is told only when the rest is good."""
    cells = [
        [alike(a, b) for a, b in zip(row, want, strict=False)] if want else [False] * len(row)
        for row, want in zip(given, [*right, *([[]] * len(given))], strict=False)
    ]
    good = all(all(row) for row in cells[: len(right)])
    count = "" if not good or len(given) == len(right) else "few" if len(given) < len(right) else "many"
    return {"cells": cells, "count": count, "done": good and len(given) == len(right)}


def alike(given: str, right: str | None) -> bool:
    """``[1,2]`` and ``[1, 2]`` are the same list, and a text is right without its quotes too."""
    text = given.strip()
    if right is None:
        return text.lower() in NOTHING
    if text == right or repr(text) == right or YES_NO.get(text.lower()) == right:
        return True
    for form in (text, text.replace(",", ".")):
        try:
            value = ast.literal_eval(form)
        except (ValueError, SyntaxError, TypeError):
            continue
        if repr(value) == right:
            return True
    return False
