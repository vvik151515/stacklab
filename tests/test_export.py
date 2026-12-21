"""Word export: every piece of text in the chapter AST appears in the document, in order."""

from __future__ import annotations

import io
import re
from pathlib import Path
from typing import Any

from docx import Document

from tanoda.config import Config
from tanoda.export.docx import export_chapter
from tanoda.server.content import Library

REPO = Path(__file__).resolve().parents[1]
FIXTURE = Path(__file__).parent / "fixtures" / "standard" / "P"


def _texts(node: dict[str, Any]) -> list[str]:
    if node["type"] in ("text", "inline_code", "term"):
        return [node.get("text") or ""]
    if node["type"] == "code":
        return [line for line in (node.get("text") or "").split("\n") if line.strip()]
    return [t for child in node.get("children", []) for t in _texts(child)]


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def _document_text(blob: bytes) -> str:
    """Paragraph and table text in body order."""
    doc = Document(io.BytesIO(blob))
    paragraphs = {p._p: p.text for p in doc.paragraphs}
    tables = {t._tbl: t for t in doc.tables}
    parts: list[str] = []
    for el in doc.element.body.iterchildren():
        if el in paragraphs:
            parts.append(paragraphs[el])
        elif el in tables:
            parts.extend(cell.text for row in tables[el].rows for cell in row.cells)
    return _norm("\n".join(parts))


def test_every_ast_text_is_in_the_document_in_order() -> None:
    lib = Library.load(REPO, Config(repo_root=REPO, config_file=None, pack_roots={"P": FIXTURE}))
    data = lib.chapter("P1")
    assert data is not None
    text = _document_text(export_chapter(data, FIXTURE / "P1"))
    pos = 0
    for piece in (p for p in (_norm(t) for t in _texts(data["body"])) if p):
        found = text.find(piece, pos)
        assert found >= 0, f"missing or out of order: {piece!r}"
        pos = found
    assert "Interaktív elem" not in text  # the fixture has no interactive element
    assert "Forrás: The Python Language Reference" in text
    assert "variable" in text  # glossary table
