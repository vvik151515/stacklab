"""Which whole numbers a condition lets through: the picture behind "at least", "up to" and "fewer than"."""

from __future__ import annotations

import ast
import operator
from collections.abc import Callable
from typing import Any

SOURCE = {"kind": "run", "label": "a feltételt minden számra kiszámoltuk"}
MAX_NUMBERS = 40
COMPARE: dict[type[ast.cmpop], Callable[[Any, Any], bool]] = {
    ast.Lt: operator.lt,
    ast.LtE: operator.le,
    ast.Gt: operator.gt,
    ast.GtE: operator.ge,
    ast.Eq: operator.eq,
    ast.NotEq: operator.ne,
}


def _value(node: ast.expr, n: int) -> int:
    if isinstance(node, ast.Name) and node.id == "n":
        return n
    if isinstance(node, ast.Constant) and type(node.value) is int:
        return node.value
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod) and (by := _value(node.right, n)):
        return _value(node.left, n) % by
    raise ValueError("Csak az n nevet, egész számokat és a % jelet használd.")


def _true(node: ast.expr, n: int) -> bool:
    if isinstance(node, ast.BoolOp):
        return (all if isinstance(node.op, ast.And) else any)([_true(v, n) for v in node.values])
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
        return not _true(node.operand, n)
    if isinstance(node, ast.Compare) and all(type(op) in COMPARE for op in node.ops):
        values = [_value(v, n) for v in (node.left, *node.comparators)]
        return all(COMPARE[type(op)](a, b) for op, a, b in zip(node.ops, values, values[1:], strict=False))
    raise ValueError("Ez nem feltétel: összehasonlítást írj, például n >= 3.")


def fits(test: str, first: int, last: int) -> dict[str, Any]:
    if not first <= last < first + MAX_NUMBERS:
        raise ValueError(f"Legfeljebb {MAX_NUMBERS} szám fér a számegyenesre.")
    try:
        tree = ast.parse(test.strip(), mode="eval").body
    except SyntaxError as exc:
        raise ValueError("Ez a feltétel nem érvényes Python.") from exc
    return {"source": SOURCE, "fits": [n for n in range(first, last + 1) if _true(tree, n)]}
