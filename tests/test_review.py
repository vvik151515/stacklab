from pathlib import Path

import pytest

from tanoda import registry, review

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
    assert review.state(review.load(chapter), "human", h) is registry.State.IN_PROGRESS


def test_recorded_review_is_done_and_does_not_change_the_hash(chapter: Path) -> None:
    before = registry.content_hash(chapter)
    review.record(chapter, "human", "owner", "approved", "1-3. rész")
    review.write_sheet(REG.chapter("P1"), chapter, 1)
    assert registry.content_hash(chapter) == before
    revs = review.load(chapter)
    assert review.state(revs, "human", before) is registry.State.DONE
    assert review.state(revs, "independent", before) is registry.State.IN_PROGRESS


def test_edit_after_review_makes_it_stale(chapter: Path) -> None:
    review.record(chapter, "independent", "external-expert", "approved")
    (chapter / "chapter.md").write_text("---\ntitle: Próba\n---\n\nMás szöveg.\n", encoding="utf-8")
    assert review.state(review.load(chapter), "independent", registry.content_hash(chapter)) is registry.State.STALE


def test_changes_requested_is_failed(chapter: Path) -> None:
    review.record(chapter, "human", "learner", "changes-requested", notes="a 3. rész nehéz")
    assert review.state(review.load(chapter), "human", registry.content_hash(chapter)) is registry.State.FAILED


@pytest.mark.parametrize(
    ("kind", "by", "verdict"),
    [("ai", "owner", "approved"), ("human", "Kovács Béla", "approved"), ("human", "owner", "ok")],
)
def test_record_rejects_bad_values(chapter: Path, kind: str, by: str, verdict: str) -> None:
    with pytest.raises(review.ReviewError):
        review.record(chapter, kind, by, verdict)


def test_sheet_keeps_text_outside_the_markers(chapter: Path) -> None:
    review.write_sheet(REG.chapter("P1"), chapter, 1)
    path = chapter / review.SHEET_FILE
    path.write_text(path.read_text(encoding="utf-8") + "\nKézi megjegyzés.\n", encoding="utf-8")
    review.record(chapter, "human", "owner", "approved")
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
    assert states["P1"]["human_review"] is registry.State.IN_PROGRESS
    review.record(pack / "P1", "human", "owner", "approved")
    states = {s.chapter.id: s.states for s in registry.compute(REG, {"P": pack}, level="v0.2")}
    assert states["P1"]["human_review"] is registry.State.DONE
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
