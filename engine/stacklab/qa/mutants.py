"""Do the checks notice a wrong program, and accept a right one written another way?

**Wrong changes.** The reference solution is spoiled in one place at a time,
and the exercise's checks run on the result. A change that no check notices is
a gap: a learner could make that mistake and still see "every check passed".
The changes are the mistakes beginners make:

- a limit moved by one: ``>=`` to ``>``;
- another operation: ``+`` and ``-``, ``*`` and ``/``, ``//`` to ``/``, ``%`` to ``//``;
- rounding a quotient before the last step;
- ``and`` for ``or``, a ``not`` left out;
- one side forgotten: ``max(a, b)`` or ``a or b`` with a part left out (not in the learner's own ``assert``);
- a cleaning step left out: ``strip``, ``lower``, ``upper``;
- a printed number with the wrong sign (not in the trial calls and the messages of a test).

Some changes do not matter, for example ``>`` and ``>=`` when searching for a
maximum. Those are listed with the reason in ``checks/mutants.yaml``. An entry
names one change, or a whole part of the program that the task does not ask
for: a function, or ``main`` for the lines outside functions::

    - program: gy-osszeg
      change: "szam > legnagyobb -> szam >= legnagyobb"
      why: an equal number leaves the maximum as it was
    - program: v-archivum
      part: main
      why: only the function is asked for, the printed table is an extra

**Harmless rewrites.** The same program with comments that name the expected
output, with other spacing and quotes, and with ``1_000`` for ``1000`` must
still pass. A check that fails on these reads the text of the program where it
should look at what the program does.
"""

from __future__ import annotations

import ast
import copy
import io
import tokenize
from collections.abc import Callable, Iterator
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

import yaml

NEIGHBOUR: dict[type[ast.cmpop], type[ast.cmpop]] = {ast.GtE: ast.Gt, ast.Gt: ast.GtE, ast.LtE: ast.Lt, ast.Lt: ast.LtE}
OTHER: dict[type[ast.operator], type[ast.operator]] = {
    ast.Add: ast.Sub,
    ast.Sub: ast.Add,
    ast.Mult: ast.Div,
    ast.Div: ast.Mult,
    ast.FloorDiv: ast.Div,
    ast.Mod: ast.FloorDiv,
}
CLEANING = ("strip", "lower", "upper")
FILE = "mutants.yaml"
MAIN = "main"
WORKERS = 8

Change = Callable[[ast.AST], ast.AST]


@dataclass(frozen=True)
class Variant:
    change: str
    part: str  # the function it is in, or MAIN
    source: str


@dataclass
class Known:
    """The changes that are known not to matter in one program."""

    changes: set[str] = field(default_factory=set)
    parts: set[str] = field(default_factory=set)


def _is_text(node: ast.AST) -> bool:
    return isinstance(node, ast.JoinedStr) or (isinstance(node, ast.Constant) and isinstance(node.value, str))


def _divides(node: ast.AST) -> bool:
    """The quotient itself or a product with it: the part that is rounded too early."""
    if not isinstance(node, ast.BinOp):
        return False
    return isinstance(node.op, ast.Div) or (
        isinstance(node.op, ast.Mult) and (_divides(node.left) or _divides(node.right))
    )


def _call(name: str, value: ast.AST) -> ast.AST:
    return ast.parse(f"{name}({ast.unparse(value)})", mode="eval").body


def _negative(node: ast.AST) -> ast.AST:
    return ast.parse(f"-({ast.unparse(node)})", mode="eval").body


def _shown(node: ast.AST, parent: ast.AST | None, own: set[str]) -> bool:
    """A value the program prints. ``print(f(3))`` only tries out the learner's own function."""
    if _is_text(node) or (isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in own):
        return False
    if isinstance(parent, ast.FormattedValue):
        return node is parent.value
    prints = isinstance(parent, ast.Call) and isinstance(parent.func, ast.Name) and parent.func.id == "print"
    return prints and isinstance(parent, ast.Call) and node in parent.args


def _sides(node: ast.AST) -> list[ast.expr]:
    return node.values if isinstance(node, ast.BoolOp) else node.args if isinstance(node, ast.Call) else []


def _changes(node: ast.AST, parent: ast.AST | None, own: set[str], tested: bool) -> Iterator[Change]:
    """The ways to spoil one node. Each works on a copy of it and returns what stands in its place."""
    if isinstance(node, ast.Compare):
        for k, op in enumerate(node.ops):
            if (other := NEIGHBOUR.get(type(op))) is not None:

                def limit(n: ast.AST, k: int = k, new: type[ast.cmpop] = other) -> ast.AST:
                    assert isinstance(n, ast.Compare)  # noqa: S101 - the copy has the same shape
                    n.ops[k] = new()
                    return n

                yield limit
    if isinstance(node, ast.BinOp) and not _is_text(node.left) and not _is_text(node.right):
        if type(node.op) in OTHER:

            def operation(n: ast.AST) -> ast.AST:
                assert isinstance(n, ast.BinOp)  # noqa: S101
                n.op = OTHER[type(n.op)]()
                return n

            yield operation
        if _divides(node) and not _divides(parent or ast.Pass()):
            yield lambda n: _call("round", n)
    if isinstance(node, ast.BoolOp):

        def other_word(n: ast.AST) -> ast.AST:
            assert isinstance(n, ast.BoolOp)  # noqa: S101
            n.op = ast.Or() if isinstance(n.op, ast.And) else ast.And()
            return n

        yield other_word
    two = isinstance(node, ast.BoolOp) or (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id in ("max", "min")
        and not any(isinstance(a, ast.Starred) for a in node.args)
    )
    count = len(_sides(node)) if two and not tested else 0
    for k in range(count if count > 1 else 0):

        def forgotten(n: ast.AST, k: int = k) -> ast.AST:
            rest = _sides(n)
            del rest[k]
            return rest[0] if len(rest) == 1 else n

        yield forgotten
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
        yield lambda n: n.operand if isinstance(n, ast.UnaryOp) else n
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr in CLEANING:
        # int(" 5 ") works without strip
        number = (
            isinstance(parent, ast.Call) and isinstance(parent.func, ast.Name) and parent.func.id in ("int", "float")
        )
        if not (number and node.func.attr == "strip"):
            yield lambda n: n.func.value if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) else n
    if _shown(node, parent, own):
        yield _negative


def _set(tree: ast.AST, old: ast.AST, new: ast.AST) -> None:
    for parent in ast.walk(tree):
        for name, value in ast.iter_fields(parent):
            if value is old:
                setattr(parent, name, new)
                return
            if isinstance(value, list) and any(v is old for v in value):
                value[next(k for k, v in enumerate(value) if v is old)] = new
                return


def variants(source: str) -> Iterator[Variant]:
    """The program spoiled in one place, every way in ``_changes``."""
    tree = ast.parse(source)
    nodes = list(ast.walk(tree))
    parents = {id(child): node for node in nodes for child in ast.iter_child_nodes(node)}
    functions = [n for n in tree.body if isinstance(n, ast.FunctionDef)]
    parts = {id(n): f.name for f in functions for n in ast.walk(f)}
    own = {f.name for f in functions}
    tested = {id(n) for a in nodes if isinstance(a, ast.Assert) for n in ast.walk(a.test)}
    messages = {id(n) for a in nodes if isinstance(a, ast.Assert) and a.msg for n in ast.walk(a.msg)}
    seen = {ast.unparse(tree)}
    for i, node in enumerate(nodes):
        if id(node) in messages:
            continue
        for change in _changes(node, parents.get(id(node)), own, id(node) in tested):
            changed = copy.deepcopy(tree)
            twin = list(ast.walk(changed))[i]
            before = ast.unparse(twin)
            new = change(twin)
            if new is not twin:
                _set(changed, twin, new)
            code = ast.unparse(changed)
            if code not in seen:
                seen.add(code)
                yield Variant(f"{before} -> {ast.unparse(new)}", parts.get(id(node), MAIN), code)


def rewrites(source: str, stdout: str) -> dict[str, str]:
    """The same program written another way, by what is different."""
    tokens = list(tokenize.generate_tokens(io.StringIO(source).readline))
    commented = {t.start[0] for t in tokens if t.type == tokenize.COMMENT}
    ends = {t.start[0] for t in tokens if t.type == tokenize.NEWLINE} - commented
    note = "  # " + " ".join(stdout.split())
    lines = source.split("\n")
    grouped = list(lines)
    for t in reversed(tokens):
        if t.type == tokenize.NUMBER and t.string.isdecimal() and int(t.string) >= 1000:
            row, start = t.start[0] - 1, t.start[1]
            grouped[row] = f"{grouped[row][:start]}{int(t.string):_}{grouped[row][t.end[1] :]}"
    return {
        "comments with the expected output": "\n".join(x + note if k in ends else x for k, x in enumerate(lines, 1)),
        "other spacing and quotes": ast.unparse(ast.parse(source)),
        "1_000 for 1000": "\n".join(grouped),
    }


def accepted(chapter_dir: Path) -> dict[str, Known]:
    """The changes that are known not to matter, by exercise id."""
    file = chapter_dir / "checks" / FILE
    out: dict[str, Known] = {}
    if file.is_file():
        for entry in yaml.safe_load(file.read_text(encoding="utf-8")) or []:
            what = entry.get("change") or entry.get("part")
            if not str(entry.get("why") or "").strip():
                raise ValueError(f"checks/{FILE}: {entry.get('program')}: {what}: why is missing")
            known = out.setdefault(str(entry["program"]), Known())
            (known.changes if entry.get("change") else known.parts).add(str(what))
    return out


def unnoticed(source: str, passes: Callable[[str], bool], known: Known) -> list[str]:
    """Problems of one reference solution: unnoticed changes, and exceptions that are no longer needed."""
    found = list(variants(source))
    with ThreadPoolExecutor(WORKERS) as pool:
        slipped = [v for v, passed in zip(found, pool.map(lambda v: passes(v.source), found), strict=True) if passed]
    changes = {v.change for v in slipped if v.part not in known.parts}
    parts = {v.part for v in slipped}
    return [f"no check notices this change: {c}" for c in sorted(changes - known.changes)] + [
        f"checks/{FILE} lists a change that is noticed or does not exist: {c}"
        for c in sorted((known.changes - changes) | (known.parts - parts))
    ]
