"""New situations (ADR 0017): fair tasks, repeatable variants, diagnosis, choice, and evidence."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

import pytest

from stacklab import registry
from stacklab.learning import advice, assess, situations

ROOT = Path(__file__).resolve().parents[1]
PACKS = {k: ROOT / "content" / "packs" / k for k in ("P", "D")}  # a situation may count for a chapter of another pack

SUM = '''
TITLE = "Összeg"
CHAPTER = "P1"
OBJECTIVES = "P1.o2"
TASK = "Add össze: $a és $b."
STARTER = """
a = $a
b = $b
"""
SOLUTION = """
a = $a
b = $b
print("Összeg:", a + b)
"""
WHY = "Az összeadás jele a `+`."
MISTAKES = [
    ("Szorzás összeadás helyett.", """
a = $a
b = $b
print("Összeg:", a * b)
"""),
    ("Kivonás.", """
a = $a
b = $b
print("Összeg:", a - b)
"""),
]
def make(rng):
    return {"a": rng.randint(3, 500), "b": rng.randint(3, 500)}
def cases(rng, v):
    return [{}] + [{"values": {"a": rng.randint(5, 99), "b": rng.randint(5, 99)}} for _ in range(3)]
'''


@pytest.fixture
def pack(tmp_path: Path) -> Path:
    (tmp_path / "situations").mkdir()
    (tmp_path / "situations" / "sum.py").write_text(SUM, encoding="utf-8")
    return tmp_path


def _sum(pack: Path) -> situations.Situation:
    return situations.find({"P": pack})["sum"]


def test_listing_the_situations_runs_none_of_them(pack: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def refuse(*args: object) -> None:
        raise AssertionError("a situation was run just to read its title")

    monkeypatch.setattr(situations.sandbox, "run_files", refuse)
    found = _sum(pack)
    assert (found.title, found.chapter, found.objectives) == ("Összeg", "P1", ("P1.o2",))


def test_a_situation_without_its_constants_is_named(pack: Path) -> None:
    (pack / "situations" / "empty.py").write_text("TITLE = 'x'\n", encoding="utf-8")
    with pytest.raises(situations.SituationError, match=r"empty\.py: CHAPTER, OBJECTIVES"):
        situations.find({"P": pack})


def test_the_shipped_situations_are_fair() -> None:
    reg = registry.load(ROOT / "content")
    assert situations.problems(reg, PACKS, ROOT / "content", seeds=3) == []
    known = situations.find(PACKS)
    for cid in sorted(d.parent.name for d in PACKS["P"].glob("*/chapter.md")):
        assert sum(1 for s in known.values() if s.chapter == cid) >= 3, cid


def test_a_seed_always_gives_the_same_task_and_hides_the_solution(pack: Path) -> None:
    s = _sum(pack)
    situations._make.cache_clear()
    first = situations.public(s, 7)
    situations._make.cache_clear()
    assert situations.public(s, 7) == first
    assert situations.public(s, 8)["starter"] != first["starter"]
    assert "solution" not in first and "a + b" not in str(first)


def test_a_program_is_judged_on_cases_the_task_does_not_show(pack: Path) -> None:
    s = _sum(pack)
    start = situations.public(s, 7)["starter"]
    good = situations.check(s, 7, start + '\nc = a + b\nprint("Összeg:", c)')
    assert good["passed"] and good["right"] == good["total"] == 4
    shown = situations.public(s, 7)["example"]["output"]
    fixed = situations.check(s, 7, start + f"\nprint({shown.strip()!r})")
    assert not fixed["passed"] and fixed["right"] == 1 and fixed["failed"]["shown"] is False


def test_a_known_mistake_is_named(pack: Path) -> None:
    s = _sum(pack)
    start = situations.public(s, 7)["starter"]
    assert situations.check(s, 7, start + '\nprint("Összeg:", a * b)')["mistake"] == "Szorzás összeadás helyett."
    other = situations.check(s, 7, start + '\nprint("Összeg:", a + b + 1)')
    assert other["mistake"] is None and not other["passed"]


def test_the_named_mistake_holds_the_drawn_values(pack: Path) -> None:
    file = pack / "situations" / "sum.py"
    file.write_text(SUM.replace('"Kivonás."', '"Kivonás: $a - $b."'), encoding="utf-8")
    a, b = (situations.public(_sum(pack), 7)["starter"].split()[k] for k in (2, 5))
    named = situations.check(_sum(pack), 7, f'print("Összeg:", {a} - {b})')["mistake"]
    whys = [m["why"] for m in situations.variant(file, 7)["mistakes"]]
    assert whys[1] == f"Kivonás: {a} - {b}." and named in (None, whys[1])


@pytest.mark.parametrize(
    ("program", "kind"), [("print(x)", "NameError"), ("print(", "SyntaxError"), ("b = input()", "EOFError")]
)
def test_a_program_that_fails_gets_its_error(pack: Path, program: str, kind: str) -> None:
    failed = situations.check(_sum(pack), 7, program)["failed"]
    assert failed["error"]["type"] == kind and failed["explanation"]


def test_a_removed_starting_value_is_named(pack: Path) -> None:
    s = _sum(pack)
    shown = situations.public(s, 7)["example"]["output"].strip()
    failed = situations.check(s, 7, f"print({shown!r})")["failed"]  # right on the shown case only
    assert failed["error"]["type"] == "LookupError" and "a változót" in failed["error"]["message"]


def test_an_endless_loop_is_stopped(pack: Path) -> None:
    assert situations.check(_sum(pack), 7, "while True:\n    pass", timeout=1.0)["error"] == "Timeout"
    loud = situations.check(_sum(pack), 7, "while True:\n    print('x' * 99)", timeout=5.0)
    assert loud["failed"]["error"]["type"] == "RuntimeError"


def test_an_unfair_situation_is_reported(pack: Path) -> None:
    reg = registry.load(ROOT / "content")
    file = pack / "situations" / "sum.py"
    broken = (
        SUM.replace("a * b", "b + a")
        .replace("P1.o2", "P1.o9 P3.o1")
        .replace('print("Összeg:", a + b)', "print(f'{a+b}')")
    )
    file.write_text(broken, encoding="utf-8")
    found = "\n".join(situations.problems(reg, {"P": pack}, ROOT / "content", seeds=1))
    assert "objective P1.o9 does not exist" in found
    assert "P3 is not P1 or one of its prerequisites" in found
    assert "has not taught yet" in found
    file.write_text(SUM.replace("a * b", "b + a"), encoding="utf-8")
    assert "do not catch the known mistake" in "\n".join(
        situations.problems(reg, {"P": pack}, ROOT / "content", seeds=1)
    )


def test_one_chapter_can_be_checked_alone(tmp_path: Path) -> None:
    (tmp_path / "situations").mkdir()
    for name in ("p1_a.py", "p10_b.py", "p2_c.py"):
        (tmp_path / "situations" / name).write_text(SUM, encoding="utf-8")
    names = [f.name for f in situations.files_of({"P": tmp_path}, only="P1")]
    assert names == ["p1_a.py"]
    assert len(situations.files_of({"P": tmp_path})) == 3


BROKEN = """
TITLE = "Hiányzó zárójel"
KIND = "debug"
CHAPTER, OBJECTIVES = "P1", "P1.o5"
TASK = "Javítsd ki a programot, hogy kiírja a $a és a $b összegét."
STARTER = "print($a + $b"
SOLUTION = "print($a + $b)"
WHY = "A nyitó zárójelnek nem volt párja, ezért a program el sem indult."
MISTAKES = [("Kivonás lett belőle.", "print($a - $b)"), ("Csak az egyik számot írja ki.", "print($a)")]


def make(rng):
    return {"a": rng.randint(2, 90), "b": rng.randint(2, 90)}
def cases(rng, v):
    return [{}]
"""


def test_a_program_to_repair_may_fail_to_start(tmp_path: Path) -> None:
    """A missing bracket is a mistake to find too; any other kind of task still starts from valid Python."""
    (tmp_path / "situations").mkdir()
    file = tmp_path / "situations" / "p1_zarojel.py"
    reg = registry.load(ROOT / "content")
    file.write_text(BROKEN, encoding="utf-8")
    assert not [p for p in situations.problems(reg, {"P": tmp_path}, ROOT / "content", seeds=1) if "starter" in p]
    file.write_text(BROKEN.replace('KIND = "debug"', 'KIND = "program"'), encoding="utf-8")
    found = situations.problems(reg, {"P": tmp_path}, ROOT / "content", seeds=1)
    assert any("the starter is not valid Python" in p for p in found)


def _event(item: str, kind: str, ts: str, chapter: str = "P1", **payload: Any) -> dict[str, Any]:
    return {"chapter": chapter, "item": item, "kind": kind, "payload": payload, "ts": ts}


def test_only_the_first_variant_is_new() -> None:
    got = situations.attempts(
        [
            _event("helyzet:a:1", "start", "2026-12-22T10:00:01Z"),
            _event("helyzet:a:1", "check", "2026-12-22T10:00:02Z", passed=False),
            _event("helyzet:a:1", "check", "2026-12-22T10:00:03Z", passed=True),
            _event("helyzet:a:1", "reveal", "2026-12-22T10:00:04Z"),
            _event("helyzet:a:2", "start", "2026-12-22T10:00:05Z"),
            _event("helyzet:a:2", "reveal", "2026-12-22T10:00:06Z"),
            _event("helyzet:b:1", "start", "2026-12-22T10:00:07Z"),
            _event("gy1", "check", "2026-12-22T10:00:08Z", passed=True),
        ]
    )
    assert [(a.situation, a.new, a.tries, a.outcome) for a in got] == [
        ("a", True, 2, "solved"),
        ("a", False, 0, "revealed"),
        ("b", True, 0, "open"),
    ]


DAY = "2026-12-{:02d}T12:00:00Z"


def _failed_then(*later: tuple[int, str]) -> list[situations.Attempt]:
    """A situation whose solution was shown on the 1st, and later variants: day and outcome."""
    events = [_event("helyzet:a:0", "start", DAY.format(1)), _event("helyzet:a:0", "reveal", DAY.format(1))]
    for n, (day, kind) in enumerate(later, 1):
        payload = {"passed": True} if kind == "check" else {}
        events += [_event(f"helyzet:a:{n}", k, DAY.format(day), **p) for k, p in (("start", {}), (kind, payload))]
    return situations.attempts(events)


def test_a_failure_can_be_made_up_for_days_after_the_solution_was_shown() -> None:
    assert [a.repair for a in _failed_then((2, "check"))] == [False, False], "too soon: the solution is still fresh"
    assert [a.repair for a in _failed_then((4, "check"))] == [False, True]
    assert [a.repair for a in _failed_then((2, "check"), (4, "check"))] == [False, False, False], "shown again on day 2"
    assert [a.repair for a in _failed_then((4, "check"), (9, "check"))] == [False, True, False], "once is enough"
    assert [a.repair for a in _failed_then((4, "reveal"), (9, "check"))] == [False, True, True]


READ = '''
TITLE = "Mit ír ki?"
CHAPTER = "P1"
OBJECTIVES = "P1.o1"
KIND = "read"
TASK = "Írd le, mit ír ki."
SOLUTION = """
a = $a
print("a")
print("Érték:", a)
"""
WHY = "Az idézőjeles rész szöveg."
MISTAKES = [("Szöveg helyett szám.", """
print($a)
print("Érték:", $a)
"""), ("Fordított sorrend.", """
print("Érték:", $a)
print("a")
""")]
def make(rng):
    return {"a": rng.randint(3, 500)}
def cases(rng, v):
    return [{}]
'''


def test_a_reading_task_hides_its_answer_and_judges_what_was_written(tmp_path: Path) -> None:
    (tmp_path / "situations").mkdir()
    file = tmp_path / "situations" / "olvas.py"
    file.write_text(READ, encoding="utf-8")
    s = situations.find({"P": tmp_path})["olvas"]
    a = situations.variant(file, 1)["cases"][0]["expected"]["out"].split()[-1]
    shown = situations.public(s, 1)
    assert shown["example"] is None and "print" in shown["program"]

    right = situations.check(s, 1, f"a\nÉrték: {a}  \n\n")
    assert right["passed"] and right["settled"]
    wrong = situations.check(s, 1, f"{a}\nÉrték: {a}")
    assert (wrong["passed"], wrong["mistake"], wrong["right"]) == (False, "Szöveg helyett szám.", 1)
    slip = situations.check(s, 1, f"a\nérték:{a}")
    assert (slip["passed"], slip["almost"], slip["settled"]) == (False, True, False)
    assert situations.solution(s, 1)["output"] == f"a\nÉrték: {a}\n"

    reg = registry.load(ROOT / "content")
    assert situations.problems(reg, {**PACKS, "X": tmp_path}, ROOT / "content", seeds=1) == []
    file.write_text(READ.replace("$a", "7"), encoding="utf-8")
    found = "\n".join(situations.problems(reg, {"P": tmp_path}, ROOT / "content", seeds=4))
    assert "olvas.py: 4 seeds give only 1 different variants" in found


def test_an_unseen_situation_comes_first_then_the_oldest() -> None:
    def make(sid: str, chapter: str, objective: str) -> situations.Situation:
        return situations.Situation(sid, Path(), chapter, (objective,), sid)

    pool = [make("a", "P1", "P1.o1"), make("b", "P1", "P1.o2"), make("c", "P2", "P2.o1")]
    order = ("P1", "P2")

    def met(*ids: str) -> list[situations.Attempt]:
        return [situations.Attempt(i, 1, "P1", True, 1, "solved", "1") for i in ids]

    def pick(done: list[situations.Attempt], resting: tuple[str, ...] = ()) -> str:
        chosen = situations.choose(pool, done, {"P1.o1": 0.9, "P1.o2": 0.3}, order, resting)
        assert chosen is not None
        return chosen.id

    assert pick([]) == "b"  # the least certain objective of the earliest chapter
    assert pick(met("b")) == "c", "from another chapter, so what is needed has to be recognised (ADR 0031)"
    assert pick(met("b", "c")) == "a"
    assert pick([], ("P1.o2",)) == "a", "solved a few days ago: a second story is worth more weeks later"
    assert pick(met("b", "a", "c")) == "b"
    assert situations.choose([], [], {}, order) is None


def test_a_new_situation_is_transfer_evidence_and_a_repeated_one_is_practice() -> None:
    chapter = {"id": "P1", "meta": {"objectives": [{"id": "o1", "text": "cél"}]}, "body": {"type": "document"}}
    settled = [
        assess.Settled("a", ("P1.o1",), True, True, "2026-03-01T10:00:00Z"),
        assess.Settled("a", ("P1.o1", "P2.o1"), False, False, "2026-03-02T10:00:00Z"),
        assess.Settled("b", ("P2.o1",), True, True, "2026-03-03T10:00:00Z"),
    ]
    row = assess.assessment(chapter, [], {}, settled, {"P1.o1": {"a"}})["objectives"][0]
    assert (row["transfer"]["n"], row["transfer"]["right"], row["transfer"]["items"]) == (1, 1, ["a"])
    assert (row["practice"]["n"], row["practice"]["right"]) == (1, 0)


def _state(cid: str, number: int, weak: bool = False, **kw: Any) -> advice.ChapterState:
    side = {"p": 0.1 if weak else 0.9, "n": 1, "right": 0 if weak else 1, "level": "weak" if weak else "mastered"}
    objective = {"id": "o1", "text": f"{cid} célja", "theory": {**side, "items": ["k1"]}, "practice": {"n": 0}}
    return advice.ChapterState(cid, number, cid, [objective], anchors={"k1": "kerdes-k1"}, **kw)


def test_advice_puts_a_gap_the_next_chapter_needs_first() -> None:
    chapters = [
        _state("P1", 1, weak=True, started=True, practised=True, finished=True),
        _state("P2", 2, weak=True, started=True, practised=True, finished=True),
        _state("P3", 3),
    ]
    steps = advice.next_steps(chapters, lambda _: {"P2"}, None, 2)
    assert [(s["kind"], s.get("chapter")) for s in steps] == [
        ("repeat", "P2"),
        ("repeat", "P1"),
        ("situation", None),
        ("chapter", "P3"),
    ]
    assert steps[0]["link"] == "/olvaso/P2#kerdes-k1" and "A 3. fejezet erre épül." in steps[0]["reason"]
    assert "erre épül" not in steps[1]["reason"]


def test_advice_to_look_at_what_has_stayed_comes_before_a_fresh_situation() -> None:
    chapters = [_state("P1", 1, started=True, practised=True, finished=True)]
    steps = advice.next_steps(chapters, lambda _: set(), None, 2, lasting=3)
    assert [s["title"] for s in steps] == ["Nézd meg, mi maradt meg"]
    assert "3 célnál" in steps[0]["reason"]


def test_advice_for_a_beginner_is_the_first_chapter() -> None:
    steps = advice.next_steps([_state("P1", 1), _state("P2", 2)], lambda _: set(), None, 0)
    assert [(s["kind"], s["chapter"]) for s in steps] == [("chapter", "P1")]


CALLED = '''
TITLE = "Duplázás"
CHAPTER = "P5"
OBJECTIVES = "P5.o1"
TASK = "Írj egy `dupla(x)` függvényt, amely visszaadja a dupláját."
SOLUTION = """
def dupla(x):
    return x * 2
print(dupla($a))
"""
WHY = "A `return` adja vissza az értéket."
MISTAKES = [
    ("Négyzet duplázás helyett.", "def dupla(x):\\n    return x * x\\n"),
    ("Hozzáadás duplázás helyett.", "def dupla(x):\\n    return x + 2\\n"),
]
def make(rng):
    return {"a": rng.randint(3, 500)}
def cases(rng, v):
    return [{"call": f"dupla({x})"} for x in (v["a"], 0, 1, 7)]
'''


def test_a_called_function_is_judged_by_its_value_not_by_what_is_printed(tmp_path: Path) -> None:
    (tmp_path / "situations").mkdir()
    (tmp_path / "situations" / "twice.py").write_text(CALLED, encoding="utf-8")
    twice = situations.find({"P": tmp_path})["twice"]
    right = situations.check(twice, 1, "def dupla(x):\n    return x + x\n\nprint('A duplája:', dupla(4))\n")
    assert right["passed"], right["failed"]
    silent = situations.check(twice, 1, "def dupla(x):\n    print(x * 2)\n")
    assert not silent["passed"]
    assert "hiányzik belőle a `return`" in silent["mistake"]
    assert situations.check(twice, 1, "def dupla(x):\n    return x * x\n")["mistake"] == "Négyzet duplázás helyett."


def test_a_new_operation_may_be_used_only_when_the_task_describes_it(pack: Path) -> None:
    """Learning a function from its description cannot be practised on functions the chapters already taught."""
    reg = registry.load(ROOT / "content")
    file = pack / "situations" / "sum.py"
    new = SUM.replace('print("Összeg:", a + b)', 'print("Összeg:".center(20), a + b)')

    def found(text: str) -> str:
        file.write_text(text, encoding="utf-8")
        return "\n".join(situations.problems(reg, {"P": pack}, ROOT / "content", seeds=1))

    assert "has not taught yet: meth:center" in found(new)
    named = new.replace('CHAPTER = "P1"', 'CHAPTER = "P1"\nDESCRIBED = "meth:center"')
    assert "no quoted line of the task names it" in found(named)
    quoted = named.replace("és $b.", "és $b.\\n\\n> str.center(width)")
    assert not re.search("center", found(quoted))


def test_no_sample_line_of_a_task_runs_into_the_next_one_or_breaks_in_the_middle() -> None:
    """Two sample lines under each other became one line on the page, and `$t1`_`lista.txt` was three pieces."""
    folder = Path(__file__).parents[1] / "content" / "packs"
    for file in sorted([*folder.glob("*/situations/*.py"), *folder.glob("*/challenges/*.py")]):
        text = re.search(r'^TASK = r?"""\n(.*?)^"""', file.read_text(encoding="utf-8"), re.S | re.M)
        assert text, file.name
        prose = re.sub(r"^```.*?^```", "", text[1], flags=re.S | re.M)
        assert not re.search(r"^`.*[^\s]\n`", prose, re.M), f"{file.name}: two sample lines become one"
        assert not re.search(r"§_|_§", re.sub(r"`[^`\n]+`", "§", prose)), f"{file.name}: a name falls into pieces"
