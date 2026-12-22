"""Do the checks notice a wrong comparison?

Every ``<``, ``<=``, ``>`` and ``>=`` of a reference solution is changed to its
neighbour (``>=`` to ``>``), one at a time, and the exercise's checks run on
the result. A change that no check notices is a gap: a learner could make
that mistake at a limit and still see "every check passed".

Some changes do not matter, for example ``>`` and ``>=`` when searching for a
maximum. Those are listed with the reason in ``checks/mutants.yaml``::

    - program: gy-osszeg
      change: "szam > legnagyobb -> szam >= legnagyobb"
      why: an equal number leaves the maximum as it was
"""

from __future__ import annotations

import ast
import copy
from collections.abc import Callable, Iterator
from pathlib import Path

import yaml

NEIGHBOUR: dict[type[ast.cmpop], type[ast.cmpop]] = {ast.GtE: ast.Gt, ast.Gt: ast.GtE, ast.LtE: ast.Lt, ast.Lt: ast.LtE}
FILE = "mutants.yaml"


def variants(source: str) -> Iterator[tuple[str, str]]:
    """``(change, changed source)`` for every comparison with an order."""
    tree = ast.parse(source)
    for i, node in enumerate(ast.walk(tree)):
        if not isinstance(node, ast.Compare):
            continue
        for k, op in enumerate(node.ops):
            if type(op) not in NEIGHBOUR:
                continue
            changed = copy.deepcopy(tree)
            twin = list(ast.walk(changed))[i]
            if isinstance(twin, ast.Compare):  # always: the copy has the same shape
                twin.ops[k] = NEIGHBOUR[type(op)]()
            yield f"{ast.unparse(node)} -> {ast.unparse(twin)}", ast.unparse(changed)


def accepted(chapter_dir: Path) -> dict[str, set[str]]:
    """The changes that are known not to matter, by exercise id."""
    file = chapter_dir / "checks" / FILE
    out: dict[str, set[str]] = {}
    if file.is_file():
        for entry in yaml.safe_load(file.read_text(encoding="utf-8")) or []:
            if not str(entry.get("why") or "").strip():
                raise ValueError(f"checks/{FILE}: {entry.get('program')}: {entry.get('change')}: why is missing")
            out.setdefault(str(entry["program"]), set()).add(str(entry["change"]))
    return out


def unnoticed(source: str, passes: Callable[[str], bool], known: set[str]) -> list[str]:
    """Problems of one reference solution: unnoticed changes, and exceptions that are no longer needed."""
    survived = {change for change, code in variants(source) if passes(code)}
    return [f"no check notices this change: {c}" for c in sorted(survived - known)] + [
        f"checks/{FILE} lists a change that is noticed or does not exist: {c}" for c in sorted(known - survived)
    ]
