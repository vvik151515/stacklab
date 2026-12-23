"""Test cases the learner makes up before the code (ADR 0032)."""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Any

import pytest

from stacklab.config import load_config
from stacklab.core.parse import parse_chapter
from stacklab.learning import planning, situations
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
            if "files" in shape:
                case = planning.case_of(
                    shape, "kedd: rendben", {}, folder={f["name"]: f["text"] for f in shape["files"]}
                )
                trial = {"case": case, "label": "", "said": {}, "unsaid": [planning.SCREEN, *shape["writes"]]}
                assert planning.run_own_files(shape, found[1], [trial])[0]["passed"], (cid, exercise)
                got, _ = situations.run_job({"mode": "run", "program": found[1], "cases": [case]}, 10)
                assert set(got[0].get("files", {})) <= set(shape["writes"]), (cid, exercise)
                continue
            rows = planning.run_own(found[1], [{"case": {"values": shape["values"]}, "label": "", "expected": ""}])
            assert rows[0]["error"] is None, (cid, exercise, rows)
            offered += 1
    assert offered >= 5


FILES = [{"name": "be.txt", "text": "3\n4\n", "encoding": "utf-8", "newline": "lf"}]
OLD = {"name": "ossz.txt", "text": "régi\n", "encoding": "utf-8", "newline": "lf"}
SUMS = """
try:
    with open("be.txt", encoding="utf-8") as f:
        szamok = [int(sor) for sor in f if sor.strip()]
except FileNotFoundError:
    raise SystemExit("Nincs be.txt.")
except ValueError:
    raise SystemExit("Hibás sor: ez nem szám.")
with open("ossz.txt", "w", encoding="utf-8") as f:
    print(sum(szamok), file=f)
print("Kész:", len(szamok))
"""
EARLY = SUMS.replace("\ntry:", '\nopen("ossz.txt", "w").close()\ntry:', 1)  # empties the old result first


def _said(case: dict[str, str | None], **said: str) -> dict[str, Any]:
    shape = planning.form(SUMS, "", given=[*FILES, OLD])
    assert shape is not None and shape["writes"] == ["ossz.txt"]
    told = {planning.SCREEN: said.get("screen", ""), "ossz.txt": said.get("ossz", "")}
    return planning.try_files(shape, SUMS, [EARLY], planning.case_of(shape, "", {}, folder=case), told)


def test_a_case_may_consist_of_files() -> None:
    """Chapters 20 and 21 offered no examples of one's own, because their tasks read files (casebook C083)."""
    new: dict[str, str | None] = {"be.txt": "5\n", "ossz.txt": "régi\n"}
    assert _said({f["name"]: f["text"] for f in [*FILES, OLD]}, screen="Kész: 2")["verdict"] == "example"
    assert _said(new, screen="Kész: 1", ossz="5")["verdict"] == "right"
    assert _said(new, screen="Kész: 2", ossz="5")["off"] == [planning.SCREEN]
    assert _said(new, screen="kész:1", ossz="5")["verdict"] == "almost"
    assert _said(new, screen="Kész: 1", ossz="régi")["off"] == ["ossz.txt"]


def test_a_part_left_out_is_named_and_not_judged() -> None:
    case: dict[str, str | None] = {"be.txt": "5\n", "ossz.txt": "régi\n"}
    got = _said(case, screen="Kész: 1")
    assert (got["verdict"], got["unsaid"]) == ("right", ["ossz.txt"])


@pytest.mark.parametrize("old", ["", "régi"])
def test_a_missing_file_is_a_case_and_the_old_result_must_stay(old: str) -> None:
    got = _said({"be.txt": None, "ossz.txt": "régi\n"}, screen="Nincs be.txt.", ossz=old)
    assert (got["verdict"], got["unsaid"], got["catches"]) == ("right", [], 1), "one mistake empties the file"


def test_the_file_of_an_earlier_run_can_lie_there_although_the_task_shows_none() -> None:
    shape = planning.form(SUMS, "", given=FILES)
    assert shape is not None and [f["name"] for f in shape["files"]] == ["be.txt"]
    case = planning.case_of(shape, "", {}, folder={"be.txt": None, "ossz.txt": "régi\n"})
    got = planning.try_files(shape, SUMS, [EARLY], case, {planning.SCREEN: "Nincs be.txt."})
    assert (got["verdict"], got["catches"]) == ("right", 1)


def test_the_learners_own_words_count_up_to_the_colon() -> None:
    shape = planning.form(SUMS, "", given=FILES, own_words=True)
    assert shape is not None
    case = planning.case_of(shape, "", {}, folder={"be.txt": "sok\n"})
    said = {planning.SCREEN: "Hibás sor: a sok betűkből áll"}
    assert planning.try_files(shape, SUMS, [], case, said)["verdict"] == "right"
    assert planning.try_files({**shape, "own_words": False}, SUMS, [], case, said)["verdict"] == "wrong"


def test_the_learners_program_runs_on_cases_with_files() -> None:
    shape = planning.form(SUMS, "", given=[*FILES, OLD])
    assert shape is not None
    case = planning.case_of(shape, "", {}, folder={"ossz.txt": "régi\n"})
    trial = {"case": case, "label": "", "said": {planning.SCREEN: "Nincs be.txt."}, "unsaid": []}
    assert planning.run_own_files(shape, SUMS, [trial])[0]["passed"]
    (row,) = planning.run_own_files(shape, EARLY, [trial])
    assert not row["passed"] and "ossz.txt" in row["actual"]
    assert planning.run_own_files(shape, EARLY, [{**trial, "unsaid": ["ossz.txt"]}])[0]["passed"]


SAVES = """import json
with open("be.txt", encoding="utf-8") as f:
    sorok = f.read().split()
with open("ki.json", "w", encoding="utf-8") as f:
    json.dump({"nevek": sorok, "arany": len(sorok) / 1, "ures": not sorok}, f)
"""


@pytest.mark.parametrize(
    ("said", "verdict"),
    [
        ('{"nevek": ["a", "b"], "arany": 2.0, "ures": false}', "right"),
        ('{\n  "ures": false,\n  "arany": 2,\n  "nevek": [\n    "a",\n    "b"\n  ]\n}\n', "right"),
        ('{"nevek": ["b", "a"], "arany": 2, "ures": false}', "wrong"),
        ('{"nevek": ["a", "b"], "arany": 2, "ures": 0}', "wrong"),
        ('{"nevek": ["a", "b"], "arany": 2, "ures": false,}', "wrong"),
    ],
)
def test_in_a_json_file_only_the_data_counts(said: str, verdict: str) -> None:
    given = [{"name": "be.txt", "text": "a", "encoding": "utf-8", "newline": "lf"}]
    shape = planning.form(SAVES, "", given=given)
    assert shape is not None and shape["writes"] == ["ki.json"]
    case = planning.case_of(shape, "", {}, folder={"be.txt": "a b"})
    assert planning.try_files(shape, SAVES, [], case, {"ki.json": said})["verdict"] == verdict


def test_a_file_of_a_case_is_stored_like_the_one_of_the_task() -> None:
    """The byte order mark and the line ends are the point of the task with two lists of names."""
    given = [{"name": "be.txt", "text": "Anna\n", "encoding": "utf-8-sig", "newline": "crlf"}]
    program = 'print(open("be.txt", "rb").read())\n'
    shape = planning.form(program, "", given=given)
    assert shape is not None
    case = planning.case_of(shape, "", {}, folder={"be.txt": "Béla\n"})
    said = {planning.SCREEN: repr("\ufeffBéla\r\n".encode())}
    assert planning.try_files(shape, program, [], case, said)["verdict"] == "right"
    latin = planning.form(program, "", given=[{**given[0], "encoding": "cp1250"}])
    assert latin is not None
    with pytest.raises(ValueError, match="ebben a kódolásban nincs ilyen jel: λ"):
        planning.case_of(latin, "", {}, folder={"be.txt": "λ"})


def test_a_case_may_have_both_keyboard_input_and_files() -> None:
    program = 'with open("be.txt", "a", encoding="utf-8") as ki:\n    ki.write(input() + "\\n")\n'
    shape = planning.form(program, "", given=FILES)
    assert shape is not None and shape["stdin"] and shape["writes"] == ["be.txt"]
    case = planning.case_of(shape, "5", {}, folder={"be.txt": "3\n"})
    assert planning.try_files(shape, program, [], case, {"be.txt": "3\n5"})["verdict"] == "right"


@pytest.mark.parametrize(
    ("program", "names"),
    [
        ('uj = Path("a.uj")\nuj.write_text("1")\nuj.replace("a.txt")\n', ["a.txt"]),
        ('KI = "b.txt"\nwith open(KI, mode="a") as ki:\n    ki.write("1")\n', ["b.txt"]),
        ('print(open("a.txt").read().replace("a", "b"))\n', []),
        ('def ment(ut):\n    open(ut, "w").close()\n', None),
    ],
)
def test_the_written_files_are_read_from_the_program(program: str, names: list[str] | None) -> None:
    assert planning.written(ast.parse(program)) == names


LOTS = """import random
from datetime import date

ALAP = 3
huzott = random.randint(1, 6)


def dupla(x):
    return x * 2


def negyszer(x):
    return dupla(dupla(x)) + ALAP


def dob():
    return random.randint(1, 6)


def ketto():
    return dob() + dob()


def huzas(x):
    return x + huzott


def ev():
    return date.today().year


x = dob()
print(negyszer(x), huzas(x))
"""


def test_a_program_that_draws_lots_still_has_functions_to_call() -> None:
    """One function of the parity task (F2) draws lots; the other two always answer the same."""
    told = frozenset({"dupla", "negyszer", "dob", "ketto", "huzas", "ev"})
    shape = planning.form(LOTS, "", told)
    assert shape == {"stdin": False, "values": {}, "call": ["dupla", "negyszer"]}
    case = planning.case_of(shape, "", {}, "negyszer(1)")
    wrong = [LOTS.replace("x * 2", "x + 2")]
    assert planning.try_out(shape, LOTS, wrong, case, "7") == {"verdict": "right", "catches": 1, "mistakes": 1}
    assert planning.form(LOTS, "", frozenset({"dob", "ketto", "huzas", "ev"})) is None
    assert (
        planning.form(LOTS.replace("import random", "from random import randint").replace("random.", ""), "", told)
        == shape
    )


# tasks to program without a case of one's own, and why
NO_OWN_CASE = {
    ("P1", "v-jelentes"): "the editor is empty, so the names of the values are the learner's",
    ("P1", "pj-monitor"): "the same",
    ("M1", "pj-modell"): "draws lots",
    ("E1a", "gy-keret"): "its input is another function",
    ("K4", "gy-forditas"): "its input is a folder with programs",
}


def test_only_the_present_moment_makes_a_program_with_dates_unsteady() -> None:
    """Times written in the task give the same answer on any day (casebook C086)."""
    head = "from datetime import date, datetime\nmikor = input()\n"
    steady = head + 'print(datetime.strptime(mikor, "%Y-%m-%d").weekday())\n'
    assert planning.form(steady, "") == {"stdin": True, "values": {}}
    for asks in ("datetime.now()", "date.today()", "datetime.utcnow()"):
        assert planning.form(head + f"print(mikor, {asks})\n", "") is None, asks


def test_every_task_to_program_offers_a_case_of_ones_own() -> None:
    """ADR 0033 promised it for each task; files switched it off without a word (casebook C083)."""
    library = Library.load(ROOT, load_config(ROOT))
    without = set()
    for cid, src in library.sources().items():
        for n in parse_chapter(src.file.read_text(encoding="utf-8")).body.walk():
            p = n.attrs.get("params") or {}
            if n.type != "directive" or n.attrs["name"] not in ("exercise", "exam", "project") or "check" not in p:
                continue
            elsewhere = p.get("place") == "folder" or p.get("data") or p.get("ladder") == "try"
            if elsewhere or p.get("kind") in ("debug", "design", "predict", "choose"):
                continue
            if library.planning_task(cid, p["id"]) is None:
                without.add((cid, p["id"]))
    assert {w for w in without if not w[0].startswith("U")} == set(NO_OWN_CASE)
