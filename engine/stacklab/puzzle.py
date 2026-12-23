"""A sample solution in pieces: the last help before the whole of it (ADR 0033).

Whoever cannot start a program can often still tell which line comes next. The lines that the starting code already
has stay in their place, the rest is mixed up, and the indentation is taken off. A line of a known wrong solution may
be among them, next to the right one it resembles. What the learner puts together is judged by the checks of the task,
so any order that works is right.
"""

from __future__ import annotations

import ast
import difflib
import random
import re
import textwrap
from typing import Any

MAX_PIECES = 12
MIN_PIECES = 3
ALIKE = 0.72  # below this a wrong line belongs to another way of solving the task


def make(reference: str, starter: str = "", wrong: list[str] | None = None, seed: str = "") -> dict[str, Any] | None:
    """``before`` and ``after`` are given, ``pieces`` are to be put between them. ``None``: too short to be a puzzle."""
    lines, given = reference.strip("\n").split("\n"), starter.strip("\n").split("\n")
    head = _common(lines, given)
    while head and not lines[head - 1].strip():
        head -= 1
    tail = _common(lines[head:][::-1], given[head:][::-1])
    middle = lines[head : len(lines) - tail]
    groups = _statements(reference.strip("\n"), head, len(lines) - tail)
    if len(groups) < MIN_PIECES or not all(any(ln.strip() for ln in g) for g in groups):
        return None
    pieces = [_flat(g) for g in _merged(groups)]
    trap = _trap(middle, wrong or [])
    mixed = pieces + ([trap] if trap else [])
    order = random.Random(seed)  # noqa: S311 - only mixes the pieces
    while True:
        order.shuffle(mixed)
        if [p for p in mixed if p != trap] != pieces:
            break
    after = lines[len(lines) - tail :] if tail else []
    return {
        "before": "\n".join(lines[:head]),
        "after": "\n".join(after).strip("\n"),
        "pieces": mixed,
        "trap": bool(trap),
    }


def right_so_far(reference: str, before: str, placed: list[str]) -> int:
    """How many pieces, from the top, stand as they do in the sample. Empty lines do not count."""
    sample, mine = _full(reference), _full(before)
    for k, piece in enumerate(placed):
        mine += _full(piece)
        if mine != sample[: len(mine)]:
            return k
    return len(placed)


def _full(text: str) -> list[str]:
    return [ln.rstrip() for ln in text.split("\n") if ln.strip()]


def _common(a: list[str], b: list[str]) -> int:
    n = 0
    for x, y in zip(a, b, strict=False):
        if x != y:
            break
        n += 1
    return n


def _statements(source: str, start: int, end: int) -> list[list[str]]:
    """The lines between two places, grouped so that no statement and no text in quotes is cut in two."""
    lines = source.split("\n")
    joined: set[int] = set()  # a line that belongs to the one above it
    for n in ast.walk(ast.parse(source)):
        if isinstance(n, ast.FunctionDef) and ast.get_docstring(n) is not None:
            joined |= set(range(n.lineno, n.body[0].end_lineno or n.lineno))  # a function goes with its description
        simple = isinstance(n, ast.stmt) and not hasattr(n, "body")
        if simple or isinstance(n, ast.expr):
            joined |= set(range(n.lineno, n.end_lineno or n.lineno))  # type: ignore[attr-defined]
    out: list[list[str]] = []
    for i in range(start, end):
        if not lines[i].strip() and i not in joined:
            continue
        if i in joined and out:
            out[-1].append(lines[i])
        else:
            out.append([lines[i]])
    return out


def _merged(groups: list[list[str]]) -> list[list[str]]:
    """At most ``MAX_PIECES``: the smallest neighbours are joined, but never one that steps out of the block above."""
    out = [list(g) for g in groups]
    while len(out) > MAX_PIECES:
        fits = [k for k in range(len(out) - 1) if _depth(out[k + 1][0]) >= _depth(out[k][0])]
        if not fits:
            break
        k = min(fits, key=lambda k: (len(out[k]) + len(out[k + 1]), k))
        out[k : k + 2] = [out[k] + out[k + 1]]
    return out


def _depth(line: str) -> int:
    return len(line) - len(line.lstrip())


def _flat(group: list[str]) -> str:
    return textwrap.dedent("\n".join(group))


def _trap(right: list[str], wrong: list[str]) -> str | None:
    """A line of a known wrong solution that differs only a little from a line of the sample."""
    sample = [ln.strip() for ln in right if ln.strip()]
    known = _names("\n".join(sample))
    best: tuple[float, str] | None = None
    for program in wrong:
        for line in (ln.strip() for ln in program.split("\n")):
            if not line or line.startswith(("#", '"""', "def ", "import ")) or line in sample or not _whole(line):
                continue
            if _names(line) - known:  # another name for the same thing would teach nothing
                continue
            score = max(difflib.SequenceMatcher(None, line, s).ratio() for s in sample)
            if score >= ALIKE and (best is None or score > best[0]):
                best = score, line
    return best[1] if best else None


def _names(code: str) -> set[str]:
    return set(re.findall(r"[^\W\d]\w*", code))


def _whole(line: str) -> bool:
    """Is it a statement of its own, not the middle of a longer one?"""
    try:
        ast.parse(line + "\n    pass" if line.endswith(":") else line)
    except SyntaxError:
        return line.startswith(("elif ", "return ", "break", "continue"))
    return True
