from pathlib import Path

import pytest

from stacklab import registry
from stacklab.qa import review

REPO = Path(__file__).resolve().parents[1]
REG = registry.load(REPO / "content")


@pytest.fixture
def chapter(tmp_path: Path) -> Path:
    d = tmp_path / "P1"
    d.mkdir()
    (d / "chapter.md").write_text("---\ntitle: Próba\n---\n\nSzöveg.\n", encoding="utf-8")
    return d


def test_no_review_is_in_progress(chapter: Path) -> None:
    h = registry.content_hash(chapter)
    assert review.state(review.load(chapter), "independent", h) is registry.State.IN_PROGRESS


def test_recorded_review_is_done_and_does_not_change_the_hash(chapter: Path) -> None:
    before = registry.content_hash(chapter)
    review.record(chapter, "independent", "external-expert", "approved", "1-3. rész")
    review.write_sheet(REG.chapter("P1"), chapter, 1)
    assert registry.content_hash(chapter) == before
    assert review.state(review.load(chapter), "independent", before) is registry.State.DONE


def test_edit_after_review_makes_it_stale(chapter: Path) -> None:
    review.record(chapter, "independent", "external-expert", "approved")
    (chapter / "chapter.md").write_text("---\ntitle: Próba\n---\n\nMás szöveg.\n", encoding="utf-8")
    assert review.state(review.load(chapter), "independent", registry.content_hash(chapter)) is registry.State.STALE


def test_changes_requested_is_failed(chapter: Path) -> None:
    review.record(chapter, "independent", "peer", "changes-requested", notes="a 3. rész pontatlan")
    h = registry.content_hash(chapter)
    assert review.state(review.load(chapter), "independent", h) is registry.State.FAILED


@pytest.mark.parametrize(
    ("kind", "by", "verdict"),
    [
        ("ai", "external-expert", "approved"),
        ("independent", "Kovács Béla", "approved"),
        ("independent", "peer", "ok"),
        # ADR 0014: the owner and the learner cannot approve correctness, and "human" is gone
        ("independent", "owner", "approved"),
        ("independent", "learner", "approved"),
        ("independent", "maintainer", "approved"),
        ("human", "owner", "approved"),
    ],
)
def test_record_rejects_bad_values(chapter: Path, kind: str, by: str, verdict: str) -> None:
    with pytest.raises(review.ReviewError):
        review.record(chapter, kind, by, verdict)


def test_sheet_keeps_text_outside_the_markers(chapter: Path) -> None:
    review.write_sheet(REG.chapter("P1"), chapter, 1)
    path = chapter / review.SHEET_FILE
    path.write_text(path.read_text(encoding="utf-8") + "\nKézi megjegyzés.\n", encoding="utf-8")
    review.record(chapter, "independent", "external-expert", "approved")
    review.write_sheet(REG.chapter("P1"), chapter, 1)
    text = path.read_text(encoding="utf-8")
    assert "Kézi megjegyzés." in text
    assert text.count(review.START) == 1
    assert "Állapot: **rendben**" in text


def test_registry_status_reads_reviews(tmp_path: Path) -> None:
    import shutil

    pack = tmp_path / "P"
    shutil.copytree(REPO / "content" / "packs" / "P" / "P1", pack / "P1")
    states = {s.chapter.id: s.states for s in registry.compute(REG, {"P": pack}, level="v0.2")}
    assert states["P1"]["independent_review"] is registry.State.IN_PROGRESS
    assert "human_review" not in states["P1"]
    review.record(pack / "P1", "independent", "external-expert", "approved")
    states = {s.chapter.id: s.states for s in registry.compute(REG, {"P": pack}, level="v0.2")}
    assert states["P1"]["independent_review"] is registry.State.DONE
    assert states["P1"]["code_examples"] is registry.State.DONE  # the QA record is still current


def test_sheet_check_sees_a_stale_sheet(chapter: Path) -> None:
    c = REG.chapter("P1")
    assert not review.is_current(c, chapter, 1)
    review.write_sheet(c, chapter, 1)
    assert review.is_current(c, chapter, 1)
    (chapter / "chapter.md").write_text("---\ntitle: Próba\n---\n\nMás.\n", encoding="utf-8")
    assert not review.is_current(c, chapter, 1)


def test_sheet_lists_marked_inferences(chapter: Path) -> None:
    (chapter / "claims.yaml").write_text(
        "claims:\n- id: c1\n  text: t\n  evidence:\n  - {type: run, example: ex1}\n", encoding="utf-8"
    )
    (chapter / "chapter.md").write_text(
        "---\ntitle: Próba\n---\n\n## Első\n\nEz mért tény. A gyorsítótár ezért segít. *(következtetés)*\n\n"
        "## Második\n\n*(egyszerűsítés)* A modell egy doboz. Valójában több réteg.\n",
        encoding="utf-8",
    )
    text = review.sheet(REG.chapter("P1"), chapter, 1)
    assert "Következtetések (1)" in text
    assert "Első: „A gyorsítótár ezért segít.”" in text
    assert "Második: „A modell egy doboz”" in text


def test_old_human_record_is_rejected_with_a_pointer(chapter: Path) -> None:
    (chapter / review.REVIEW_FILE).write_text(
        "reviews:\n- {kind: human, by: owner, date: 2026-12-22, content_hash: " + "a" * 64 + ", verdict: approved}\n",
        encoding="utf-8",
    )
    with pytest.raises(review.ReviewError, match="ADR 0014"):
        review.load(chapter)


def test_sheet_separates_the_four_kinds_of_checking(chapter: Path) -> None:
    text = review.sheet(REG.chapter("P1"), chapter, 1)
    heads = [line for line in text.splitlines() if line.startswith("## ")]
    assert heads == [
        "## 1. Automatikus működési és tartalmi ellenőrzés",
        "## 2. Hivatalos forrásokkal alátámasztott szakmai ellenőrzés",
        "## 3. Független szakmai felülvizsgálat",
        "## 4. Tanulói visszajelzés",
    ]
    assert "Emberi átnézés" not in text
    assert "a repóba nem kerül" in text


def test_independent_review_is_visible_but_does_not_block_the_gate() -> None:
    dims = {d.id: d for d in REG.dimensions}
    assert "human_review" not in dims
    assert dims["independent_review"].blocking is False
    statuses = registry.compute(REG, {"P": REPO / "content" / "packs" / "P"}, level="v0.3")
    result = registry.gate(REG, [s for s in statuses if s.chapter.id in ("P1", "P2", "P3", "P4")], "v0.3")
    assert not any("independent_review" in m for m in result.missing)
    assert any(m.startswith("P1/independent_review") for m in result.open)
