"""Comprehension measurement: which answers count, the mastery estimate, the tests and the per-section summary."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest

from stacklab.config import Config
from stacklab.core.parse import parse_chapter
from stacklab.learning import assess
from stacklab.server.content import Library

REPO = Path(__file__).resolve().parents[1]
P = REPO / "content" / "packs" / "P"


@pytest.fixture(scope="module")
def p4() -> dict[str, Any]:
    data = Library.load(REPO, Config(repo_root=REPO, config_file=None, pack_roots={"P": P})).chapter("P4")
    assert data is not None
    return data


def _ev(item: str, event: str, n: int, **payload: Any) -> dict[str, Any]:
    return {"item": item, "kind": event, "payload": payload, "ts": f"2026-12-22T10:00:{n:02d}Z"}


def test_items_carry_their_objectives_and_answer_key(p4: dict[str, Any]) -> None:
    items = {i.id: i for i in assess.items(p4["body"])}
    assert items["k-range"].objectives == ("o4",)
    assert items["k-range"].options == (False, True, False)
    assert items["k-beagyazott"].objectives == ("o4", "o5")
    assert items["gy-osszeg"].kind == "exercise"
    assert items["pred-range"].section == "adott-szamu-ismetles-for-es-range"
    assert assess.grade(items["k-range"], [1]) and not assess.grade(items["k-range"], [0, 1])


def test_every_section_id_matches_the_reader_anchor(p4: dict[str, Any]) -> None:
    ids = [s["id"] for s in assess.sections(p4["body"])]
    assert ids[:3] == [
        "ismetles-feltetellel-while",
        "addig-olvas-amig-jon-a-zaro-jel",
        "kilepes-es-atugras-break-es-continue",
    ]


def test_only_the_first_answer_in_each_phase_counts(p4: dict[str, Any]) -> None:
    items = assess.items(p4["body"])
    events = [
        _ev("k-range", "pretest", 1, correct=False),
        _ev("k-range", "answer", 2, correct=False),
        _ev("k-range", "answer", 3, correct=True),  # after the feedback: not evidence
        _ev("k-range", "posttest", 4, correct=True),
    ]
    obs = assess.observations(events, items)["k-range"]
    assert [(o.phase, o.correct) for o in obs] == [("pre", False), ("learn", False), ("post", True)]


def test_exercise_outcome_counts_once_and_a_reveal_is_not_a_success(p4: dict[str, Any]) -> None:
    items = assess.items(p4["body"])
    events = [
        _ev("gy-osszeg", "check", 1, passed=False),
        _ev("gy-osszeg", "check", 2, passed=True),
        _ev("gy-hostnev", "reveal", 3),
        _ev("gy-hostnev", "check", 4, passed=True),
        _ev("gy-probalkozas", "check", 5, passed=False),
    ]
    obs = assess.observations(events, items)
    assert [o.correct for o in obs["gy-osszeg"]] == [True]
    assert [o.correct for o in obs["gy-hostnev"]] == [False]
    assert [o.correct for o in obs["gy-probalkozas"]] == [False]


def test_the_post_test_does_not_raise_the_estimate(p4: dict[str, Any]) -> None:
    """Its questions were explained in the chapter, so it shows memory of the page (ADR 0021)."""
    before = [_ev("k-range", "answer", 1, correct=False)]
    after = [*before, _ev("k-range", "posttest", 2, correct=True), _ev("k-for-szoveg", "posttest", 3, correct=True)]
    first, second = (assess.assessment(p4, e, {})["objectives"] for e in (before, after))
    assert first == second


def test_an_exam_with_a_check_is_practice_evidence(p4: dict[str, Any]) -> None:
    items = assess.items(p4["body"])
    exam = next(i for i in items if i.kind == "exam")
    assert exam.checked
    rows = assess.assessment(p4, [_ev(exam.id, "check", 1, passed=True)], {})["objectives"]
    assert {r["id"] for r in rows if r["practice"]["n"]} == set(exam.objectives)
    # a task nobody can check is not a failure when its solution is opened
    design = assess.Item("v-terv", "exam", ("o1",))
    assert assess.observations([_ev("v-terv", "reveal", 1)], [design]) == {}


def test_an_objective_is_mastered_only_with_an_unseen_situation(p4: dict[str, Any]) -> None:
    def status(settled: list[assess.Settled], covered: dict[str, set[str]]) -> str:
        events = [_ev(k, "answer", n, correct=True) for n, k in enumerate(right, 1)]
        rows = assess.assessment(p4, events, {}, settled, covered)["objectives"]
        return next(str(r["status"]) for r in rows if r["id"] == "o4")

    right = [i.id for i in assess.items(p4["body"]) if i.kind in ("check", "prediction") and "o4" in i.objectives]
    exists = {"P4.o4": {"P/p4_x"}}
    new = assess.Settled("P/p4_x", ("P4.o4",), True, True, "2026-12-22T11:00:00Z")
    assert status([], {}) == "mastered"
    assert status([], exists) == "needs-situation"
    assert status([new], exists) == "mastered"
    seen = assess.Settled("P/p4_x", ("P4.o4",), True, False, "2026-12-22T11:00:00Z")
    assert status([seen], exists) == "needs-situation"
    failed = assess.Settled("P/p4_x", ("P4.o4",), False, True, "2026-12-22T11:00:00Z")
    assert status([failed], exists) == "open"
    again = assess.Settled("P/p4_x", ("P4.o4",), True, False, "2026-12-23T11:00:00Z")
    assert status([failed, again], exists) == "open", "a known task the day after shows memory"
    repaired = assess.Settled("P/p4_x", ("P4.o4",), True, False, "2026-12-27T11:00:00Z", repair=True)
    assert status([failed, repaired], exists) == "mastered", "a failure must not close the way for good"


def test_bkt_moves_with_the_evidence() -> None:
    assert assess.bkt([]) == assess.P_INIT
    up = assess.bkt([(True, 1 / 3)])
    assert up > assess.P_INIT
    assert assess.bkt([(True, 1 / 3)] * 4) > assess.MASTERED
    assert assess.bkt([(False, 1 / 3)]) < up
    # a lucky guess on a three-option question says less than a program that passes its checks
    assert assess.bkt([(True, 0.05)]) > assess.bkt([(True, 1 / 3)])


def test_theory_and_practice_are_estimated_separately(p4: dict[str, Any]) -> None:
    events = [_ev("k-range", "answer", 1, correct=True), _ev("k-for-szoveg", "answer", 2, correct=True)]
    rows = {r["id"]: r for r in assess.assessment(p4, events, {})["objectives"]}
    assert rows["o4"]["theory"]["n"] == 2 and rows["o4"]["theory"]["p"] > assess.P_INIT
    assert rows["o4"]["practice"] == {**rows["o4"]["practice"], "n": 0, "level": "no-evidence"}
    assert rows["o1"]["theory"]["level"] == "no-evidence"


def test_pre_and_post_test_gain(p4: dict[str, Any]) -> None:
    pool = [i.id for i in assess.test_items(assess.items(p4["body"]))]
    assert len(pool) == 12
    events = [_ev(iid, "pretest", k, correct=k < 3) for k, iid in enumerate(pool)]
    events += [_ev(iid, "posttest", 20 + k, correct=k < 9) for k, iid in enumerate(pool)]
    t = assess.tests(events, assess.items(p4["body"]))
    assert t["pre"]["right"] == 3 and t["post"]["right"] == 9
    assert t["gain"] == {"pre": 0.25, "post": 0.75, "normalized": round(0.5 / 0.75, 3)}


def test_section_summary_uses_runs_predictions_and_the_learners_rating(p4: dict[str, Any]) -> None:
    events = [_ev("ex4", "run", 1, exit_code=0), _ev("pred-range", "answer", 2, kind="prediction", correct=True)]
    fb = {"adott-szamu-ismetles-for-es-range": {"clarity": "partly", "difficulty": "hard"}}
    row = next(
        s for s in assess.section_summary(p4["body"], events, fb) if s["id"] == "adott-szamu-ismetles-for-es-range"
    )
    assert row["tried"] == 1 and row["predicted_right"] == 1 and row["clarity"] == "partly"


def test_a_short_try_is_practice_not_evidence() -> None:
    library = Library.load(REPO, Config(repo_root=REPO, config_file=None, pack_roots={"P": P}))
    p1 = library.chapter("P1")
    assert p1 is not None
    tries = [i for i in assess.items(p1["body"]) if i.id.startswith("pb-")]
    assert len(tries) >= 5 and not any(i.checked for i in tries)
    events = [_ev(i.id, "check", n, passed=True) for n, i in enumerate(tries)]
    assert all(r["practice"]["n"] == 0 for r in assess.assessment(p1, events, {})["objectives"])


OWN = """:::exercise id=gy1 objective=o1 check=gy1 ladder=guided place=folder
Lépésenként.
:::

:::exercise id=gy2 objective=o1 check=gy2 ladder=independent place=folder
Egyedül.
:::

:::project id=pj1 objective=o1 check=pj1 place=folder
Projekt.
:::

:::project id=pj2 check=pj2
Más projekt.
:::
"""


def _own(events: list[dict[str, Any]], own_work: bool = True) -> dict[str, Any]:
    meta = {"objectives": [{"id": "o1", "text": "cél", "own_work": own_work}]}
    chapter = {"id": "K4", "meta": meta, "body": parse_chapter(OWN).body.to_dict()}
    seen = [assess.Settled("K/k4_x", ("K4.o1",), True, True, f"2026-12-22T0{n}:00:00Z") for n in range(3)]
    seen += [assess.Settled("K/k4_x", ("K4.o1",), True, False, f"2026-12-22T0{n}:00:00Z") for n in (4, 5)]
    row: dict[str, Any] = assess.assessment(chapter, events, {}, seen, {"K4.o1": {"K/k4_x"}})["objectives"][0]
    return row


def test_a_way_of_working_is_mastered_only_with_work_of_ones_own() -> None:
    """Quizzes and one-function situations marked "hands over a repository" as mastered (casebook C065)."""
    guided = [_ev("gy1", "check", 1, passed=True)]
    assert _own(guided, own_work=False)["missing"] == []
    row = _own(guided)
    assert row["missing"] == ["own-work"] and row["status"] == "open"
    assert row["own_work"] == {"items": ["gy2", "pj1"], "done": False}
    assert _own([*guided, _ev("pj1", "check", 2, passed=True)])["status"] == "mastered"


def test_own_work_after_seeing_the_solution_counts_days_later() -> None:
    shown = [_ev("gy1", "check", 1, passed=True), _ev("gy2", "reveal", 2)]
    again = _ev("gy2", "check", 3, passed=True)
    assert "own-work" in _own([*shown, again])["missing"]
    assert "own-work" not in _own([*shown, {**again, "ts": "2026-12-26T10:00:00Z"}])["missing"]


def test_the_same_folder_handed_in_again_shows_nothing_new() -> None:
    """The solution copied on one day counted three days later, with a second press of the button (C082)."""

    def passed(day: int, work: str) -> dict[str, Any]:
        return {**_ev("gy2", "check", 1, passed=True, work=work), "ts": f"2026-12-{day}T10:00:00Z"}

    shown = [_ev("gy1", "check", 1, passed=True), _ev("gy2", "reveal", 2), passed(22, "a")]
    assert "own-work" in _own([*shown, passed(26, "a")])["missing"]
    assert "own-work" in _own([*shown, passed(26, "a"), passed(27, "a")])["missing"]
    assert "own-work" not in _own([*shown, passed(26, "a"), passed(27, "b")])["missing"]


WRITES = """:::check id=k1 objective=o1
Kérdés?

- [x] igen
- [ ] nem
:::

:::exercise id=gy1 objective=o1 check=gy1 ladder=guided
Feladat.
:::

:::exercise id=gy2 objective=o1 check=gy2 ladder=independent
Feladat.
:::
"""


def test_reading_a_program_does_not_show_that_one_can_be_written() -> None:
    """Three rounds of questions and one reading situation were enough for "you write into a file" (C082)."""
    body = parse_chapter(WRITES).body.to_dict()
    answers = [_ev("k1", kind, n, correct=True) for n, kind in enumerate(("pretest", "answer", "posttest"), 1)]
    answers += [{**_ev("k1", "review", 4, correct=True), "ts": f"2026-12-{day}T10:00:00Z"} for day in (24, 26)]

    def missing(events: list[dict[str, Any]], reads: bool, writes: bool = True) -> list[str]:
        meta = {"objectives": [{"id": "o1", "text": "cél", "writes": writes}]}
        chapter = {"id": "P8", "meta": meta, "body": body}
        one = assess.Settled("P/x", ("P8.o1",), True, True, "2026-12-27T10:00:00Z", reads=reads)
        row = assess.assessment(chapter, events, {}, [one], {"P8.o1": {"P/x"}})["objectives"][0]
        return list(row["missing"])

    assert missing(answers, reads=True, writes=False) == [], "an objective about reading only"
    assert missing(answers, reads=True) == ["writing"]
    assert missing(answers, reads=False) == [], "the situation asked for a program"
    assert missing([*answers, _ev("gy1", "check", 5, passed=True)], reads=True) == ["writing"], "the steps were given"
    assert missing([*answers, _ev("gy2", "check", 5, passed=True)], reads=True) == []
    helped = [_ev("gy2", "reveal", 5), _ev("gy2", "check", 6, passed=True)]
    assert "writing" in missing([*answers, *helped], reads=True)


def test_a_project_is_measured_only_when_it_names_its_objectives() -> None:
    assert [i.id for i in assess.items(parse_chapter(OWN).body.to_dict())] == ["gy1", "gy2", "pj1"]


def _solved(sid: str, day: str, correct: bool = True, new: bool = True) -> assess.Settled:
    return assess.Settled(sid, ("P4.o1",), correct, new, f"2026-{day}T10:00:00Z")


def test_knowledge_is_lasting_only_when_a_later_situation_shows_it() -> None:
    """ADR 0031: what works on the day it was learned may only be fresh in memory."""
    assert assess.lasting([], "P4.o1") is None
    first = _solved("s1", "03-01")
    assert assess.lasting([first], "P4.o1") == {"since": "2026-03-01", "done": False, "due": "2026-03-15"}
    soon = _solved("s2", "03-10")
    assert assess.lasting([first, soon], "P4.o1")["done"] is False, "nine days are not enough"  # type: ignore[index]
    late = _solved("s2", "03-15")
    assert assess.lasting([first, late], "P4.o1") == {"since": "2026-03-01", "done": True, "due": None}
    known = _solved("s1", "03-20", new=False)
    assert assess.lasting([first, known], "P4.o1")["done"] is True, "a known story with new data counts by then"  # type: ignore[index]


def test_forgetting_is_shown_and_can_be_made_up_for() -> None:
    first, failed = _solved("s1", "03-01"), _solved("s2", "03-20", correct=False)
    assert assess.lasting([first, failed], "P4.o1") == {"since": "2026-03-01", "done": False, "due": "2026-03-23"}
    assert assess.lasting([first, failed, _solved("s1", "03-23", new=False)], "P4.o1")["done"] is True  # type: ignore[index]
    # an hour after the solution, or two days after it, only the solution was remembered (C082)
    for day in ("03-20", "03-22"):
        early = assess.lasting([first, failed, _solved("s2", day, new=False)], "P4.o1")
        assert early == {"since": "2026-03-01", "done": False, "due": "2026-03-23"}
    near = [first, _solved("s2", "03-14", correct=False), _solved("s2", "03-15", new=False)]
    assert assess.lasting(near, "P4.o1") == {"since": "2026-03-01", "done": False, "due": "2026-03-17"}
    # a success with help from the solution starts no clock
    assert assess.lasting([_solved("s1", "03-01", correct=False)], "P4.o1") is None
