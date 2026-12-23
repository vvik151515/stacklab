"""Spaced review: the boxes, the choice of questions, and the way from a chapter to the review page."""

from __future__ import annotations

import json
import shutil
import sqlite3
from datetime import date, timedelta
from pathlib import Path
from typing import Any

import pytest

from stacklab.config import Config
from stacklab.learning import assess, recall
from stacklab.server.coach import Coach
from stacklab.server.content import Library
from stacklab.storage.store import Store

REPO = Path(__file__).resolve().parents[1]
D = date(2026, 12, 1)


def _a(day: int, correct: bool = True, guessed: bool = False) -> recall.Answer:
    return recall.Answer(D + timedelta(days=day), correct, guessed)


@pytest.mark.parametrize(
    ("answers", "box", "due"),
    [
        ([_a(0)], 1, 1),
        ([_a(0, False)], 1, 1),
        ([_a(0), _a(1)], 2, 4),
        ([_a(0), _a(1), _a(4)], 3, 11),
        ([_a(0), _a(9)], 2, 12),  # late is fine: the wait starts from the answer
        ([_a(0), _a(1), _a(2)], 2, 4),  # early: no change
        ([_a(0), _a(1), _a(2, False)], 1, 3),  # a mistake counts at any time
        ([_a(0), _a(1), _a(4, guessed=True)], 2, 7),  # a lucky guess waits the same time again
        ([_a(0), *[_a(400 * k) for k in range(1, 9)]], 6, 3290),  # the last box is the last
    ],
)
def test_the_box_follows_the_answers(answers: list[recall.Answer], box: int, due: int) -> None:
    assert recall.place(answers) == (box, D + timedelta(days=due))


def test_nothing_to_review_before_the_first_answer() -> None:
    assert recall.place([]) is None


def _item(iid: str, *objectives: str) -> assess.Item:
    return assess.Item(iid, "check", objectives, (True, False))


def _card(chapter: str, objective: str, box: int = 1, due: int = 0) -> recall.Card:
    return recall.Card(chapter, objective, "theory", box, D + timedelta(days=due))


def test_low_boxes_come_first_and_future_cards_wait() -> None:
    cards = [_card("P1", "o1", 3, -9), _card("P1", "o2", 1, 0), _card("P2", "o1", 1, -2), _card("P2", "o2", 1, 1)]
    assert [c.full for c in recall.due(cards, D)] == ["P2.o1", "P1.o2", "P1.o1"]


def test_questions_rotate_and_a_shared_question_is_asked_once() -> None:
    items = {"P1": [_item("k1", "o1"), _item("k2", "o1", "o2"), _item("k3", "o3")]}
    cards = [_card("P1", "o1"), _card("P1", "o2"), _card("P1", "o3")]
    seen = {("P1", "k1"): "2026-12-05T08:00:00Z", ("P1", "k2"): "2026-12-04T08:00:00Z"}
    assert [q.item.id for q in recall.questions(cards, items, seen)] == ["k2", "k3"]


def test_a_missed_question_comes_back_before_the_others() -> None:
    items = {"P1": [_item("k1", "o1"), _item("k2", "o1")]}
    seen = {("P1", "k1"): "2026-12-05T08:00:00Z"}
    ask = lambda missed: recall.questions([_card("P1", "o1")], items, seen, missed)[0].item.id  # noqa: E731
    assert (ask(set()), ask({("P1", "k1")})) == ("k2", "k1")


def test_chapters_alternate_where_possible() -> None:
    qs = [recall.Question(c, _item(k, "o1"), _card(c, "o1")) for c, k in (("P1", "a"), ("P1", "b"), ("P2", "c"))]
    assert [q.item.id for q in recall.mix(qs)] == ["a", "c", "b"]


# --- with a real chapter ----------------------------------------------------------------


@pytest.fixture
def world(tmp_path: Path) -> tuple[Library, Store]:
    shutil.copytree(REPO / "content" / "packs" / "P", tmp_path / "P")
    config = Config(repo_root=REPO, config_file=None, pack_roots={"P": tmp_path / "P"}, userdata=tmp_path / "u")
    return Library.load(REPO, config), Store(tmp_path / "u" / "learner.sqlite")


def _add(store: Store, chapter: str, item: str, kind: str, days_ago: int, **payload: Any) -> None:
    """An event in the past; noon, so the local day is the same in the time zones the tests run in."""
    day = date.today() - timedelta(days=days_ago)
    db = sqlite3.connect(store.path)
    with db:
        db.execute(
            "INSERT INTO events (ts, chapter, item, kind, payload) VALUES (?, ?, ?, ?, ?)",
            (f"{day.isoformat()}T12:00:00Z", chapter, item, kind, json.dumps(payload)),
        )
    db.close()


def test_a_learned_objective_comes_back_and_moves_on(world: tuple[Library, Store]) -> None:
    library, store = world
    _add(store, "P4", "k-range", "answer", 1, correct=True)
    assert Coach(library, store).review()["boxes"] == [0] * 6  # read, but not practised yet
    _add(store, "P4", "gy-osszeg", "check", 1, passed=True)

    plan = Coach(library, store).review()
    assert [(q["chapter"], q["box"]) for q in plan["questions"]] == [("P4", 1)]
    assert plan["practice"]["chapter"] == "P4"
    steps = Coach(library, store).overview()["steps"]
    assert steps[0]["kind"] == "review" and steps[0]["link"] == "/ismetles"

    q = plan["questions"][0]
    assert q["item"] != "k-range", "a question that was not asked yet comes before the one already seen"
    item = next(i for i in Coach(library, store).chapter("P4")["items"] if i.id == q["item"])
    right = [k for k, ok in enumerate(item.options) if ok]
    result = Coach(library, store).answer_review("P4", q["item"], right, "biztos")
    assert result == {"correct": True, "due": (date.today() + timedelta(days=3)).isoformat(), "box": 2}
    after = Coach(library, store).review()
    assert after["questions"] == [] and after["reviewed"] == 1


def test_a_wrong_review_answer_lowers_the_measured_level(world: tuple[Library, Store]) -> None:
    library, store = world
    _add(store, "P4", "gy-osszeg", "check", 9, passed=True)
    _add(store, "P4", "k-range", "answer", 9, correct=True)

    def theory() -> dict[str, Any]:
        found = Coach(library, store).chapter("P4")
        assert found is not None
        side: dict[str, Any] = next(o for o in found["assessment"]["objectives"] if o["id"] == "o4")["theory"]
        return side

    before = theory()
    assert Coach(library, store).answer_review("P4", "k-range", [0], None)["correct"] is False
    assert theory()["n"] == before["n"] + 1 and theory()["p"] < before["p"]
    Coach(library, store).answer_review("P4", "k-range", [1], None)  # the same day, after the feedback
    assert theory()["n"] == before["n"] + 1


def test_only_questions_of_practised_chapters_can_be_reviewed(world: tuple[Library, Store]) -> None:
    library, store = world
    assert Coach(library, store).answer_review("P4", "k-range", [1], None) is None
    assert Coach(library, store).answer_review("P4", "nincs", [1], None) is None


def test_the_text_is_read_again_only_after_a_change(world: tuple[Library, Store], tmp_path: Path) -> None:
    library, _ = world
    first = library.text("P4")
    assert first is not None and library.text("P4") is first
    md = tmp_path / "P" / "P4" / "chapter.md"
    md.write_text(md.read_text(encoding="utf-8") + "\nÚj mondat a végén.\n", encoding="utf-8")
    again = library.text("P4")
    assert again is not None and "Új mondat a végén." in json.dumps(again["body"], ensure_ascii=False)


# --- solved exercises written again (ADR 0026) --------------------------------------------


def _solved(iid: str, days: int, times: int = 0) -> recall.Rebuild:
    item = assess.Item(iid, "exercise", ("o1",), checked=True)
    return recall.Rebuild("P1", item, f"{(D - timedelta(days=days)).isoformat()}T12:00:00Z", times)


def test_the_oldest_solution_comes_back_first_and_one_a_day() -> None:
    pick = lambda *rs: (r := recall.to_rebuild(rs, D)) and r.item.id  # noqa: E731
    assert pick(_solved("a", 6)) is None
    assert pick(_solved("a", 7), _solved("b", 9)) == "b"
    assert pick(_solved("a", 7), _solved("b", 29, times=1)) == "a"
    assert pick(_solved("a", 7), _solved("b", 30, times=1)) == "b"
    assert pick(_solved("a", 9), _solved("b", 0, times=1)) is None


def test_only_solved_and_measured_tasks_are_written_again() -> None:
    items = [
        assess.Item("gy", "exercise", ("o1",), checked=True),
        assess.Item("pb", "exercise", ("o1",)),  # a short try
        assess.Item("v", "exam", ("o1",), checked=True),
        assess.Item("k", "check", ("o1",), (True, False)),
    ]
    events = [
        {"item": i, "kind": kind, "payload": {"passed": ok}, "ts": f"2026-12-0{day}T12:00:00Z"}
        for i, kind, ok, day in (
            ("gy", "check", True, 1),
            ("gy", "check", False, 2),
            ("gy", "rebuild", False, 3),
            ("gy", "rebuild", True, 4),
            ("pb", "check", True, 1),
            ("v", "check", False, 1),
            ("k", "answer", True, 1),
            ("pj-monitor", "check", True, 1),
        )
    ]
    assert [(r.item.id, r.last[:10], r.times) for r in recall.rebuilds("P1", items, events)] == [
        ("gy", "2026-12-04", 1)
    ]


def test_writing_again_is_offered_with_its_draft_and_moves_no_level(world: tuple[Library, Store]) -> None:
    library, store = world
    _add(store, "P4", "gy-osszeg", "check", 8, passed=True)
    store.save_code("P4", "gy-osszeg", "régi = 1\n")
    before = Coach(library, store).chapter("P4")
    plan = Coach(library, store).review()["rebuild"]
    assert (plan["item"], plan["days"], plan["times"], plan["draft"]) == ("gy-osszeg", 8, 0, None)
    assert plan["section"]
    store.save_code("P4", "ujra-gy-osszeg", "új = 1\n")
    assert Coach(library, store).review()["rebuild"]["draft"] == "új = 1\n"

    store.add_event("P4", "gy-osszeg", "rebuild", {"passed": False, "failed": ["x"]})
    assert Coach(library, store).review()["rebuild"]["draft"] == "új = 1\n"
    store.add_event("P4", "gy-osszeg", "rebuild", {"passed": True, "failed": []})
    after = Coach(library, store).chapter("P4")
    assert Coach(library, store).review()["rebuild"] is None
    assert before is not None and after is not None and after["assessment"] == before["assessment"]
    assert Coach(library, store).mistakes() == []
    assert store.progress("P4")["code"]["gy-osszeg"] == "régi = 1\n"
    assert store.progress("P4")["items"]["gy-osszeg"]["attempts"] == 1
    in_a_month = Coach(library, store).review(today=date.today() + timedelta(days=31))["rebuild"]
    assert (in_a_month["times"], in_a_month["draft"]) == (1, None)


def test_an_objective_that_promises_writing_gets_a_writing_situation(world: tuple[Library, Store]) -> None:
    """The reviewer's case: every question of chapter 5 right, and one program read (casebook C082)."""
    library, store = world
    for n, kind in enumerate(("pretest", "answer", "posttest")):
        for i in Coach(library, store).chapter("P5")["items"]:
            if i.kind == "check":
                _add(store, "P5", i.id, kind, 9 - n, correct=True)
    _add(store, "P5", "helyzet:p5-dobozolas:1", "start", 5)
    _add(store, "P5", "helyzet:p5-dobozolas:1", "check", 5, passed=True)
    rows = {o["id"]: o for o in Coach(library, store).chapter("P5")["assessment"]["objectives"]}
    assert [rows[o]["missing"] for o in ("o2", "o5")] == [["writing"], ["writing"]]
    # both situations of o5 are known by now, and the one met longer ago would be next: it asks for reading
    _add(store, "P5", "helyzet:p5-licenc:1", "start", 4)
    _add(store, "P5", "helyzet:p5-licenc:1", "reveal", 4)
    known = Coach(library, store).known
    drawn = Coach(library, store).draw("P5.o5")
    assert drawn is not None and not known[drawn["situation"]].reads
    _add(store, "P5", f"helyzet:{drawn['situation']}:{drawn['seed']}", "check", 0, passed=True)
    rows = {o["id"]: o for o in Coach(library, store).chapter("P5")["assessment"]["objectives"]}
    assert rows["o5"]["missing"] == [] and rows["o2"]["missing"] == ["writing"]
