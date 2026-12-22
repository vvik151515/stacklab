"""CLI helpers that do not need a git checkout."""

from __future__ import annotations

from pathlib import Path

from stacklab.cli import next_step


def test_next_step_reads_private_handover(tmp_path: Path) -> None:
    (tmp_path / "HANDOVER.md").write_text(
        "# H\n\n## Következő lépés\n\n1. Write the AST.\n\n## Other\n\nignored\n", encoding="utf-8"
    )
    out = next_step(tmp_path)
    assert "1. Write the AST." in out
    assert "ignored" not in out


def test_next_step_without_notes_points_to_roadmap(tmp_path: Path) -> None:
    assert "docs/roadmap.md" in next_step(None)
    assert "docs/roadmap.md" in next_step(tmp_path)  # folder without HANDOVER.md


def test_next_step_without_section(tmp_path: Path) -> None:
    (tmp_path / "HANDOVER.md").write_text("# H\n", encoding="utf-8")
    assert "no '## Következő lépés' section" in next_step(tmp_path)
