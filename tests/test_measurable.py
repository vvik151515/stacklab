"""Every objective can be measured and mastered, whatever the learner got wrong before (ADR 0024)."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest

from stacklab.core.parse import parse_chapter
from stacklab.learning import assess, situations
from stacklab.qa import measurable

PACKS = Path(__file__).resolve().parents[1] / "content" / "packs"
ROOTS = {p.name: p for p in PACKS.iterdir() if (p / "situations").is_dir()}
CHAPTERS = sorted(f for root in ROOTS.values() for f in root.glob("*/chapter.md"))

BODY = """# F

:::check id=k1 objective=o1
Kérdés?

- [x] igen
- [ ] nem
:::

:::exercise id=gy1 objective=o1 check=gy1
Feladat.
:::
"""
META = {"objectives": [{"id": "o1", "text": "cél"}]}


def _problems(objectives: str, stories: str = "ab") -> list[str]:
    known = [situations.Situation(s, Path(), "P1", tuple(objectives.split()), s) for s in stories]
    return measurable.problems("P1", META, parse_chapter(BODY).body.to_dict(), known)


def test_a_situation_makes_the_objective_reachable_for_everyone() -> None:
    assert _problems("P1.o1") == []


def test_an_objective_without_a_situation_is_named() -> None:
    found = _problems("P1.o2")
    assert any("P1.o1 has no situation" in p for p in found)
    assert any("gets everything wrong at first" in p and "practice" in p for p in found)


def test_one_story_does_not_show_a_skill(monkeypatch: pytest.MonkeyPatch) -> None:
    """ADR 0031: 73 of the 90 objectives could be mastered with a single story."""
    assert _problems("P1.o1", "a") == ["objective P1.o1 has one situation only (a): it needs a different one too"]
    monkeypatch.setattr(measurable, "NOT_REWORKED", frozenset({"P1"}))
    assert _problems("P1.o1", "a") == [], "a chapter that is not reworked yet keeps the old rule"


def test_an_objective_with_a_reading_situation_says_whether_it_promises_writing() -> None:
    """Quizzes and one reading situation showed "writes the result into a file" as mastered (C082)."""
    known = [situations.Situation(s, Path(), "P1", ("P1.o1",), s, reads=s == "a") for s in "ab"]
    body = parse_chapter(BODY).body.to_dict()

    def found(**more: Any) -> list[str]:
        return measurable.problems("P1", {"objectives": [{"id": "o1", "text": "cél", **more}]}, body, known)

    assert len(found()) == 1 and "`writes: true`" in found()[0]
    assert found(writes=True) == found(writes=False) == []


def test_a_rule_that_closes_the_way_after_a_failure_is_found(monkeypatch: pytest.MonkeyPatch) -> None:
    """Until v0.3.5 only the first variant of a situation counted, so one failure was final."""
    real = assess.Settled

    def first_sight_only(
        sid: str, objectives: Any, correct: bool, new: bool, ts: str, repair: bool, reads: bool
    ) -> assess.Settled:
        return real(sid, objectives, correct, new, ts)

    monkeypatch.setattr(measurable.assess, "Settled", first_sight_only)
    assert [p for p in _problems("P1.o1") if "never masters it (missing: repair)" in p]


@pytest.mark.parametrize("file", CHAPTERS, ids=lambda f: f.parent.name)
def test_every_shipped_objective_can_be_reached(file: Path) -> None:
    parsed = parse_chapter(file.read_text(encoding="utf-8"))
    known = situations.find(ROOTS).values()
    assert measurable.problems(file.parent.name, parsed.meta, parsed.body.to_dict(), known) == []
