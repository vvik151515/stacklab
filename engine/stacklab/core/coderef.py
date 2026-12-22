"""Resolve ``:::code-ref`` targets and hash them, so chapters notice when code changes."""

from __future__ import annotations

import ast
import hashlib
import re
from dataclasses import dataclass
from pathlib import Path

LINES_RE = re.compile(r"^(\d+)-(\d+)$")


@dataclass
class Snippet:
    path: str
    start: int  # 1-based, inclusive
    end: int
    text: str

    @property
    def sha256(self) -> str:
        return hashlib.sha256(self.text.encode("utf-8")).hexdigest()


class CodeRefError(ValueError):
    pass


def resolve(repo_root: Path, path: str, symbol: str | None = None, lines: str | None = None) -> Snippet:
    """Exactly one of ``symbol`` (Python, dotted for methods) or ``lines`` ("a-b")."""
    if (symbol is None) == (lines is None):
        raise CodeRefError("give exactly one of symbol= or lines=")
    rel = Path(path)
    if rel.is_absolute() or ".." in rel.parts:
        raise CodeRefError(f"path must be repository-relative: {path}")
    file = repo_root / rel
    if not file.is_file():
        raise CodeRefError(f"file not found: {path}")
    source = file.read_text(encoding="utf-8").replace("\r\n", "\n")
    src_lines = source.split("\n")
    if lines is not None:
        m = LINES_RE.match(lines)
        if not m:
            raise CodeRefError(f"lines must look like 10-24, got {lines!r}")
        start, end = int(m.group(1)), int(m.group(2))
        if not 1 <= start <= end <= len(src_lines):
            raise CodeRefError(f"lines {lines} outside 1-{len(src_lines)} in {path}")
    elif symbol is not None:
        start, end = _symbol_span(source, symbol, path)
    return Snippet(path, start, end, "\n".join(src_lines[start - 1 : end]) + "\n")


def _symbol_span(source: str, symbol: str, path: str) -> tuple[int, int]:
    if not path.endswith(".py"):
        raise CodeRefError("symbol= works for Python files only; use lines=")
    try:
        tree: ast.AST = ast.parse(source)
    except SyntaxError as exc:
        raise CodeRefError(f"cannot parse {path}: {exc}") from exc
    node: ast.AST = tree
    for part in symbol.split("."):
        found: ast.AST | None = None
        for child in ast.iter_child_nodes(node):
            if isinstance(child, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef) and child.name == part:
                found = child
                break
            if isinstance(child, ast.Assign | ast.AnnAssign) and part in _assigned_names(child):
                found = child
                break
        if found is None:
            raise CodeRefError(f"symbol {symbol!r} not found in {path}")
        node = found
    if not isinstance(node, ast.stmt):
        raise CodeRefError("symbol= must not be empty")
    first = min([node.lineno] + [d.lineno for d in getattr(node, "decorator_list", [])])
    return first, node.end_lineno or node.lineno


def _assigned_names(node: ast.Assign | ast.AnnAssign) -> set[str]:
    targets = node.targets if isinstance(node, ast.Assign) else [node.target]
    return {t.id for t in targets if isinstance(t, ast.Name)}
