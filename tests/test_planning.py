"""Test cases the learner makes up before the code (ADR 0032)."""

from __future__ import annotations

from pathlib import Path

import pytest

from stacklab import planning
from stacklab.config import load_config
from stacklab.server.content import Library

ROOT = Path(__file__).resolve().parents[1]
STARTER = "szazalek = 85\nnev = 'web01'\n"
REFERENCE = (
    STARTER + "if szazalek >= 90:\n    print(nev, 'KRITIKUS', szazalek)\nelse:\n    print(nev, 'OK', szazalek)\n"
)
WRONG = [REFERENCE.replace(">=", ">"), REFERENCE.replace("OK", "JÓ")]


def _try(szazalek: str, expected: str) -> tuple[str, int]:
    shape = planning.form(REFERENCE, STARTER)
    assert shape == {"stdin": False, "values": {"szazalek": 85, "nev": "web01"}}
    r = planning.try_out(
        shape, REFERENCE, WRONG, planning.case_of(shape, "", {"szazalek": szazalek, "nev": "db"}), expected
    )
    return r["verdict"], r["catches"]


def test_a_case_is_judged_by_the_sample_solution_and_by_what_it_catches() -> None:
    assert _try("95", "db KRITIKUS 95") == ("right", 0)
    assert _try("90", "db KRITIKUS 90") == ("right", 1)  # the border finds the wrong comparison
    assert _try("90", "db OK 90")[0] == "almost"  # the numbers agree, so the shape of the output may be all that is off
    assert _try("90", "nem tudom")[0] == "wrong"


def test_a_number_is_asked_for_by_name() -> None:
    shape = planning.form(REFERENCE, STARTER)
    assert shape is not None
    assert planning.case_of(shape, "", {"szazalek": "9,5", "nev": "5"}) == {"values": {"szazalek": 9.5, "nev": "5"}}
    with pytest.raises(ValueError, match="szazalek: ide számot írj"):
        planning.case_of(shape, "", {"szazalek": "sok"})


def test_keyboard_input_is_one_text() -> None:
    reference = "a = int(input('A: '))\nprint(10 // a)\n"
    shape = planning.form(reference, "")
    assert shape == {"stdin": True, "values": {}}
    assert planning.try_out(shape, reference, [], planning.case_of(shape, "5", {}), "2")["verdict"] == "right"
    assert planning.try_out(shape, reference, [], planning.case_of(shape, "0", {}), "2")["verdict"] == "undefined"


def test_a_function_is_tried_with_a_call() -> None:
    reference = "def kozel(a, b):\n    return [a, b, a - b < 3]\n\nprint(kozel(1, 2))\n"
    assert planning.form(reference, "") is None  # the task does not name the function
    shape = planning.form(reference, "", frozenset({"kozel"}))
    assert shape == {"stdin": False, "values": {}, "call": ["kozel"]}
    wrong = [reference.replace("<", "<=")]

    def tried(call: str, expected: str) -> tuple[str, int]:
        r = planning.try_out(shape, reference, wrong, planning.case_of(shape, "", {}, call), expected)
        return r["verdict"], r["catches"]

    assert tried("kozel(5, 2)", "[5,2,False]") == ("right", 1)
    assert tried("kozel(5, 2)", "[5, 2, True]")[0] == "wrong"
    with pytest.raises(ValueError, match="egy hívást írj ide"):
        planning.case_of(shape, "", {}, "print(1)")
    own = reference.replace("a - b", "b - a")
    (row,) = planning.run_own(own, [{"case": {"call": "kozel(9, 2)"}, "label": "", "expected": "[9, 2, False]"}])
    assert (row["passed"], row["actual"]) == (False, "[9, 2, True]")


@pytest.mark.parametrize(
    "reference",
    ["def f(x):\n    return x\n", "import random\nx = 1\nprint(random.random())\n", "x = [1]\nprint(x)\n", "x = ("],
)
def test_some_tasks_have_no_such_case(reference: str) -> None:
    assert planning.form(reference, reference) is None


def test_the_sample_solutions_run_on_the_values_shown() -> None:
    """Wherever the page offers test cases, the sample solution must accept the form it shows."""
    library = Library.load(ROOT, load_config(ROOT))
    offered = 0
    for cid in library.sources():
        chapter = library.chapter(cid)
        assert chapter is not None
        for exercise, shape in chapter["trials"].items():
            if shape["stdin"] or "call" in shape:
                continue
            found = library.planning_task(cid, exercise)
            assert found is not None
            rows = planning.run_own(found[1], [{"case": {"values": shape["values"]}, "label": "", "expected": ""}])
            assert rows[0]["error"] is None, (cid, exercise, rows)
            offered += 1
    assert offered >= 5
