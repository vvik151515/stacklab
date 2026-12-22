"""Word export: every piece of text in the chapter AST appears in the document, in order."""

from __future__ import annotations

from pathlib import Path

from stacklab.config import Config
from stacklab.export.docx import _norm, _texts, document_text, export_chapter, verify_document
from stacklab.server.content import Library

REPO = Path(__file__).resolve().parents[1]
FIXTURE = Path(__file__).parent / "fixtures" / "standard" / "P"


def test_every_ast_text_is_in_the_document_in_order() -> None:
    lib = Library.load(REPO, Config(repo_root=REPO, config_file=None, pack_roots={"P": FIXTURE}))
    data = lib.chapter("P1")
    assert data is not None
    text = document_text(export_chapter(data, FIXTURE / "P1"))
    pos = 0
    for piece in (p for p in (_norm(t) for t in _texts(data["body"])) if p):
        found = text.find(piece, pos)
        assert found >= 0, f"missing or out of order: {piece!r}"
        pos = found
    assert "Interaktív elem" not in text  # the fixture has no interactive element
    assert "Forrás: The Python Language Reference" in text
    assert "variable" in text  # glossary table


def test_verify_document_finds_a_missing_text() -> None:
    lib = Library.load(REPO, Config(repo_root=REPO, config_file=None, pack_roots={"P": FIXTURE}))
    data = lib.chapter("P1")
    assert data is not None
    blob = export_chapter(data, FIXTURE / "P1")
    assert verify_document(data, FIXTURE / "P1", blob) == []
    data["body"]["children"].append(
        {"type": "paragraph", "children": [{"type": "text", "text": "Sehol sincs ez a mondat."}]}
    )
    assert any("Sehol sincs" in p for p in verify_document(data, FIXTURE / "P1", blob))
