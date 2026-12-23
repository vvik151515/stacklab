"""no-stub: shipped engine code has no placeholders.

Flags ``raise NotImplementedError``, functions whose body is only ``pass`` or
``...``, and TODO/FIXME/XXX comments. Protocol members, ``@abstractmethod``
and ``@overload`` are allowed to have empty bodies.
"""

from __future__ import annotations

import argparse
import ast
import io
import re
import sys
import tokenize
from dataclasses import dataclass
from pathlib import Path

MARKER_RE = re.compile(r"\b(TODO|FIXME|XXX)\b")
EXEMPT_DECORATORS = {"abstractmethod", "overload"}


@dataclass
class Stub:
    path: str
    line: int
    message: str

    def __str__(self) -> str:
        return f"{self.path}:{self.line}: {self.message}"


def check_source(source: str, path: str) -> list[Stub]:
    found: list[Stub] = []
    tree = ast.parse(source)
    protocol_classes = {
        id(n) for n in ast.walk(tree) if isinstance(n, ast.ClassDef) and any(_name(b) == "Protocol" for b in n.bases)
    }
    for parent in ast.walk(tree):
        for node in ast.iter_child_nodes(parent):
            if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef):
                exempt = id(parent) in protocol_classes or any(
                    _name(d) in EXEMPT_DECORATORS for d in node.decorator_list
                )
                if not exempt and _is_empty(node.body):
                    found.append(Stub(path, node.lineno, f"function {node.name!r} has an empty body"))
            if isinstance(node, ast.Raise) and node.exc is not None and _name(node.exc) == "NotImplementedError":
                found.append(Stub(path, node.lineno, "raise NotImplementedError"))
    for tok in tokenize.generate_tokens(io.StringIO(source).readline):
        if tok.type == tokenize.COMMENT and MARKER_RE.search(tok.string):
            found.append(Stub(path, tok.start[0], f"placeholder comment: {tok.string.strip()}"))
    return sorted(found, key=lambda s: s.line)


def _name(node: ast.expr) -> str:
    if isinstance(node, ast.Call):
        node = node.func
    if isinstance(node, ast.Attribute):
        return node.attr
    return node.id if isinstance(node, ast.Name) else ""


def _is_empty(body: list[ast.stmt]) -> bool:
    stmts = body[1:] if body and _is_docstring(body[0]) else body
    if not stmts:
        return True  # docstring only
    return all(
        isinstance(s, ast.Pass)
        or (isinstance(s, ast.Expr) and isinstance(s.value, ast.Constant) and s.value.value is ...)
        for s in stmts
    )


def _is_docstring(stmt: ast.stmt) -> bool:
    return isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Constant) and isinstance(stmt.value.value, str)


def check_tree(root: Path) -> list[Stub]:
    found: list[Stub] = []
    for f in sorted(root.rglob("*.py")):
        found.extend(check_source(f.read_text(encoding="utf-8"), f.relative_to(root.parent).as_posix()))
    return found


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Fail if shipped engine code contains placeholders.")
    parser.add_argument("root", type=Path, nargs="?", default=Path("engine/stacklab"))
    args = parser.parse_args(argv)
    found = check_tree(args.root)
    for s in found:
        print(s)
    print(f"no-stub ({args.root.as_posix()}): {len(found)} finding(s)")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
