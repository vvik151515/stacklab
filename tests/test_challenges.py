"""Challenges (ADR 0025): problems that combine chapters, do not name the method, and ask for trials first."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest

from stacklab import registry
from stacklab.learning import challenges, situations

ROOT = Path(__file__).resolve().parents[1]
PACKS = {p: ROOT / "content" / "packs" / p for p in ("P", "F")}
PARKING = "p3-parkolohaz"


def _known() -> dict[str, situations.Situation]:
    return challenges.find(PACKS)


def _variant(cid: str, seed: int = 3) -> dict[str, Any]:
    return situations.variant(_known()[cid].file, seed)


def _event(kind: str, seed: int = 1, day: int = 1, **payload: Any) -> dict[str, Any]:
    item = challenges.item_id("a", seed)
    return {"chapter": "P3", "item": item, "kind": kind, "payload": payload, "ts": f"2027-01-{day:02}T12:00:00Z"}


def test_the_shipped_challenges_are_fair() -> None:
    assert challenges.problems(registry.load(ROOT / "content"), PACKS, ROOT / "content", seeds=3) == []


@pytest.mark.parametrize(
    ("change", "complaint"),
    [
        ({"objectives": ["P1.o1", "P2.o1"]}, "combines 2 chapter(s)"),
        ({"task": "Tedd egy szótárba, majd egy ciklussal írd ki."}, "gives the method away: ciklus, szótár"),
        ({"task": "Írj `dij()` programot."}, "gives the method away: dij()"),
        ({"starter": "a = 1"}, "empty editor"),
        ({"cases": [{"call": "f(1)", "expected": {}}]}, "whole program"),
        ({"help": ["egy"]}, "1 step(s) of help"),
        ({"why": "Mert így jó."}, "how to recognise"),
        ({"mistakes": []}, "0 known mistake(s)"),
    ],
)
def test_a_challenge_that_gives_itself_away_is_refused(change: dict[str, Any], complaint: str) -> None:
    v = _variant(PARKING)
    assert challenges._unfair(v) == []
    assert any(complaint in p for p in challenges._unfair({**v, **change}))


def test_a_remembered_solution_fails_on_the_problem_that_looks_the_same() -> None:
    # two problems with the same log: only the question tells which structure is needed
    popular, passed_on = "p7-konyvtar-nepszeru", "p7-konyvtar-utja"
    for mine, other in ((popular, passed_on), (passed_on, popular)):
        program = _variant(mine)["solution"]
        assert situations.check(_known()[mine], 3, program)["passed"]
        assert situations.check(_known()[other], 3, program)["right"] == 0


def test_a_trial_shows_whether_the_task_was_understood() -> None:
    c, v = _known()[PARKING], _variant(PARKING)
    night = "Parkolási idő: 0 óra 10 perc\nFizetendő: 0 Ft"
    right = challenges.try_out(c, 3, "23:55\n0:05", night)
    assert right["verdict"] == "right"
    assert "negatív" in v["mistakes"][right["catches"][0]]["why"]
    assert challenges.try_out(c, 3, "23:55\n0:05", night.replace("0 Ft", "300 Ft")) == {
        "verdict": "wrong",
        "catches": [],
    }
    assert challenges.try_out(c, 3, "23:55\n0:05", night.lower())["verdict"] == "almost"
    assert challenges.try_out(c, 3, "reggel\neste", "?")["verdict"] == "undefined"
    first = v["cases"][0]
    assert challenges.try_out(c, 3, first["stdin"], first["expected"]["out"])["verdict"] == "example"


def test_a_forgotten_closing_line_is_no_misunderstanding() -> None:
    c = _known()["p7-konyvtar-utja"]
    trial = challenges.try_out(c, 3, "Anna: Vuk\nBéla: Vuk", "Vuk: Anna után Béla\nTovábbadások: 1")
    assert trial["verdict"] == "right"


def test_the_learners_program_runs_on_their_right_trials() -> None:
    trials = [
        challenges.Trial("Anna: Vuk", "Továbbadások: 0", "right"),
        challenges.Trial("x", "y", "wrong"),
        challenges.Trial("A: V\nB: V", "V: A után B\nTovábbadások: 1", "right"),
    ]
    rows = challenges.run_trials('while input():\n    pass\nprint("Továbbadások: 0")', trials)
    assert [r["passed"] for r in rows] == [True, False]
    assert challenges.run_trials("print(1)", [trials[1]]) == []
    assert {r["error"]["type"] for r in challenges.run_trials("print(", trials)} == {"SyntaxError"}


def test_help_and_the_first_outcome_decide_the_result() -> None:
    def result(*events: dict[str, Any]) -> str:
        return challenges.records(events)[-1].result

    start = _event("start")
    assert result(start) == "open"
    assert result(start, _event("check", passed=False), _event("check", passed=True)) == "alone"
    assert result(start, _event("hint", level=1), _event("check", passed=True)) == "helped"
    assert result(start, _event("reveal"), _event("check", passed=True)) == "revealed"
    assert result(start, _event("check", passed=True), _event("hint", level=1)) == "alone"  # too late to matter


def test_a_corrected_trial_replaces_the_wrong_one() -> None:
    wrong = _event("trial", stdin="1", expected="2", verdict="wrong", catches=[])
    right = _event("trial", stdin="1", expected="3", verdict="right", catches=[0, 2])
    (record,) = challenges.records([_event("start"), wrong, right])
    assert [(t.expected, t.catches) for t in record.trials] == [("3", (0, 2))]


def test_the_review_compares_tools_and_values_the_trials() -> None:
    c = _known()["p4-edzesnaplo"]
    trial = challenges.Trial("5", "x", "right", (0, 2))
    seen = challenges.review(c, 3, "for k in range(3):\n    print(k)", [trial])
    assert seen["tools"] == ["elágazás", "while ciklus"] and seen["own_tools"] == ["for ciklus"]
    assert [m["caught"] for m in seen["mistakes"]] == [True, False, True, False]
    assert challenges.tools("print(") == []


def test_a_challenge_is_no_evidence_for_single_objectives() -> None:
    assert situations.attempts([_event("start"), _event("reveal")]) == []
