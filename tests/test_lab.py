"""Code lab: tracing, exercise checks and the Hungarian error catalogue."""

from __future__ import annotations

import json
import traceback
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest

from stacklab.core import files
from stacklab.core.parse import parse_chapter
from stacklab.lab import checks, errors, sandbox, trace


def test_trace_records_lines_calls_and_returns() -> None:
    t = trace.trace("def f(x):\n    y = x * 2\n    return y\n\na = f(3)\nprint(a)\n")
    assert t["error"] is None
    assert t["stdout"] == "6\n"
    events = [(s["line"], s["event"], s["function"]) for s in t["steps"]]
    assert events[:5] == [
        (1, "line", "<modul>"),
        (5, "line", "<modul>"),
        (2, "line", "f"),
        (3, "line", "f"),
        (3, "return", "f"),
    ]
    inner = t["steps"][3]
    assert inner["locals"]["y"] == {"type": "int", "repr": "6"}
    assert inner["stack"] == ["<modul>", "f"]
    assert t["steps"][4]["value"] == {"type": "int", "repr": "6"}


def test_trace_matches_an_independent_settrace_count() -> None:
    """The recorded line events agree with counting line events directly (no stacklab code involved)."""
    import sys

    source = "total = 0\nfor i in range(3):\n    total += i\nprint(total)\n"
    seen: list[int] = []

    def tracer(frame, event, arg):  # type: ignore[no-untyped-def]
        if frame.f_code.co_filename == "<independent>" and event == "line":
            seen.append(frame.f_lineno)
        return tracer

    code = compile(source, "<independent>", "exec")
    sys.settrace(tracer)
    try:
        exec(code, {"print": lambda *a: None})  # noqa: S102
    finally:
        sys.settrace(None)
    lines = [s["line"] for s in trace.trace(source)["steps"] if s["event"] == "line"]
    assert lines == seen


def test_trace_stops_an_endless_loop_and_explains_errors() -> None:
    loop = trace.trace("while True:\n    pass\n")
    assert loop["truncated"] is True
    assert len(loop["steps"]) == 500
    err = trace.trace("x = 1\nprint(Type(x))\n")
    assert err["error"]["type"] == "NameError"
    assert err["error"]["line"] == 2
    assert err["explanation"]["title"] == "Ismeretlen név"


def test_trace_reports_syntax_errors() -> None:
    t = trace.trace("if True\n    pass\n")
    assert t["error"]["type"] == "SyntaxError"
    assert t["steps"] == []


CHECK = '''
def check_add(solution, stdout):
    """add() összead"""
    assert solution.add(2, 3) == 5, "add(2, 3) értéke 5 kell legyen"


def check_prints_nothing(solution, stdout):
    """nem ír ki semmit"""
    assert stdout == "", "a függvény ne írjon ki semmit, csak adja vissza az eredményt"
'''


def test_checks_pass_fail_and_explain() -> None:
    ok = checks.run_checks(CHECK, "def add(a, b):\n    return a + b\n")
    assert ok["passed"] is True
    assert [c["title"] for c in ok["checks"]] == ["add() összead", "nem ír ki semmit"]
    bad = checks.run_checks(CHECK, "def add(a, b):\n    return a - b\n\nprint(add(1, 1))\n")
    assert bad["passed"] is False
    assert [c["message"] for c in bad["checks"]] == [
        "add(2, 3) értéke 5 kell legyen",
        "a függvény ne írjon ki semmit, csak adja vissza az eredményt",
    ]
    broken = checks.run_checks(CHECK, "def add(a, b)\n    return a\n")
    assert broken["passed"] is False
    assert broken["load_error"]["type"] == "SyntaxError"
    assert broken["load_error"]["line"] == 1
    assert broken["explanation"]["title"] == "Szintaktikai hiba"


def test_a_name_the_task_asks_for_is_missed_in_plain_words() -> None:
    """The learner used to get ``AttributeError: module 'solution' has no attribute 'kategoria'``."""
    out = checks.run_checks(
        "def check_a(solution, stdout):\n    'a'\n    assert solution.kategoria == 1\n"
        "def check_b(solution, stdout):\n    'b'\n    [].kategoria\n",
        "Kategoria = 1\n",
    )
    own, other = (c["message"] for c in out["checks"])
    assert own == "nincs ilyen nevű változó vagy függvény a programban: kategoria"
    assert other == "AttributeError: 'list' object has no attribute 'kategoria'"


def test_checks_run_in_the_order_of_the_file() -> None:
    """They follow the steps of the task; alphabetical order mixed them up."""
    first = 'def check_steps(solution, stdout):\n    """1. lépés"""\n'
    second = 'def check_edge(solution, stdout):\n    """2. lépés"""\n'
    source = first + second
    r = checks.run_checks(source, "x = 1\n")
    assert [c["title"] for c in r["checks"]] == ["1. lépés", "2. lépés"]


def test_a_check_can_run_the_whole_program_with_other_input() -> None:
    source = (
        'def check_other(solution, stdout):\n    """más bemenet"""\n    assert run_program("4\\n").strip() == "8"\n'
    )
    program = "print(int(input()) * 2)\n"
    ok = checks.run_checks('STDIN = "1\\n"\n' + source, program)
    assert ok["passed"], ok
    greedy = checks.run_checks('STDIN = "1\\n2\\n"\n' + source, "input()\n" + program)
    assert "több bemenetet kért" in greedy["checks"][0]["message"]


def test_a_check_can_change_the_starting_data_however_it_is_written() -> None:
    """The checks replaced the text "200000", so a program with 200_000 was called wrong (casebook C046)."""
    source = (
        'def check_named(solution, stdout):\n    """név szerint"""\n'
        '    names, out = run_with({"mp": 120})\n    assert (names["perc"], out) == (2, "2\\n")\n\n\n'
        'def check_value(solution, stdout):\n    """érték szerint"""\n'
        '    assert run_with(data={200000: 180})[1] == "3\\n"\n'
    )
    for start in ("200000", "200_000", "2 * 10 ** 5"):
        r = checks.run_checks(source, f"mp = {start}\nperc = mp // 60\nprint(perc)\n")
        assert r["passed"], (start, r)
    direct = checks.run_checks(source, "print(200000 // 60)\n")
    assert [c["passed"] for c in direct["checks"]] == [False, False]
    assert "mp" in direct["checks"][0]["message"] and "200000" in direct["checks"][1]["message"]


def test_a_check_can_change_a_starting_list() -> None:
    """A list as the new value stopped with a TypeError, and the correct program was called wrong (casebook C058)."""
    source = (
        'def check_other(solution, stdout):\n    """más lista"""\n'
        '    names, _ = run_with({"napok": ["ma", ("holnap", 2)]})\n    assert names["db"] == 2\n'
    )
    r = checks.run_checks(source, "napok = []\ndb = len(napok)\n")
    assert r["passed"], r


def test_checks_time_out() -> None:
    slow = checks.run_checks(CHECK, "while True:\n    pass\n", timeout=1)
    assert slow["passed"] is False
    assert slow["load_error"]["type"] == "Timeout"


def test_error_catalogue_reads_tracebacks() -> None:
    tb = (
        'Traceback (most recent call last):\n  File "main.py", line 1\n'
        "json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)\n"
    )
    found = errors.explain_stderr(tb)
    assert found is not None
    assert found["type"] == "JSONDecodeError"
    assert errors.explain_stderr("no exception here") is None
    for entry in errors.CATALOGUE.values():
        assert entry["title"] and entry["meaning"] and entry["causes"] and entry["check"]


MISTAKES = [  # a program that goes wrong, and what the explanation has to name
    ("szabad = 1\nprint(szabd)", "szabd. Van viszont egy hasonló: szabad."),
    ("print(qqq)", "nem ismeri: qqq."),
    ("n = 0\ndef f():\n    n = n + 1\nf()", "értéke: n."),
    ("print('500' / 2)", "jele: /. A bal oldalán ez áll: szöveg (str), a jobb oldalán ez: egész szám (int)"),
    ("print('a' + 1)", "a jobb oldalán ez: egész szám (int)"),
    ("print(3 > '2')", "jele: >. A bal oldalán ez áll: egész szám (int)"),
    ("for i in 5:\n    pass", "de az ez: egész szám (int)"),
    ("print(None[0])", "nincs érték (NoneType)"),
    ("x = 2(3)", "értéke ez: egész szám (int)"),
    ("t = (1, 2)\nt[0] = 5", "érték ez: tuple"),
    ("d = {[1]: 2}", "Ez viszont: lista (list)"),
    ("def f(a, b):\n    pass\nf(1)", "A f() hívásából kimaradt, ami ehhez a paraméterhez tartozik: 'b'"),
    ("def f(a):\n    pass\nf(1, 2)", "ennyi értéket vár: 1. A hívás ennyit adott át: 2."),
    ("len(5)", "A len() ezt kapta: egész szám (int)"),
    ("int('365 GB')", "ezt a szöveget kapta: '365 GB'"),
    ("float('3,5')", "ezt a szöveget kapta: '3,5'"),
    ("a, b, c = [1, 2]", "ennyi név áll: 3. A jobb oldalon csak ennyi érték van: 2."),
    ("a, b = [1, 2, 3]", "ennyi név áll: 2."),
    ("{'http': 80}['ftp']", "nincs ilyen kulcs: 'ftp'"),
    ("[1, 2, 3][3]", "olyan helyet kért, amely nincs"),
    ("(5).append(1)", "egész szám (int). Ennek nincs ilyen nevű művelete vagy adata: append"),
    ("import nincs_ilyen", "nem találta: nincs_ilyen"),
    ("szotar = {1: 2}\nfor k in szotar:\n    szotar[k + 1] = 0", "végigment a szótáron"),
    ("print((1 + 2", "nincs párja: ("),
    ("print('a)", "záró idézőjele hiányzik"),
    ("if 1 > 0\n    pass", "Ide kettőspont kellene"),
    ("a = 1\nif a = 1:\n    pass", "Egyetlen = áll ott"),
    ("a = 0047", "nullával kezdődik"),
    ("if 1:\nprint(1)", "ez után a sor után: 1."),
    ("a = 1\n  b = 2", "nem nyílt új blokk"),
    ("if 1:\n    a = 1\n  b = 2", "egyik fölötte lévő blokk sem"),
]


@pytest.mark.parametrize(("code", "named"), MISTAKES)
def test_an_explanation_puts_the_message_itself_into_words(code: str, named: str) -> None:
    """The messages are Python's own, so a new version that words them differently is noticed here."""
    try:
        exec(compile(code, "main.py", "exec"), {})  # noqa: S102
    except Exception as exc:
        message = exc.msg if isinstance(exc, SyntaxError) else str(exc)
        found = errors.explain_type(type(exc).__name__, message)
        printed = errors.explain_stderr("".join(traceback.format_exception(exc)))  # with „Did you mean” at the end
    assert found is not None and printed is not None
    assert named in printed["meaning"] and printed["check"] and printed["causes"] == []
    assert found["causes"] == []  # the step view and the checks know the message without the suggestion


def test_every_reading_belongs_to_a_known_error_and_is_tried() -> None:
    assert {kind for kind, *_ in errors.READINGS} <= set(errors.CATALOGUE)
    assert len(MISTAKES) >= len(errors.READINGS)
    general = errors.explain_type("ValueError", "a saját üzenetem")
    assert general is not None and general["causes"]


def test_the_message_names_the_file_as_the_chapters_do() -> None:
    for code in ("a = 1\nprint(a / 0)\n", "a = 1\nprint((a)\n"):
        r = sandbox.run_code(code, timeout=20)
        assert 'File "main.py", line 2' in r.stderr
        assert "stacklab-run" not in r.stderr


def test_check_file_gives_the_program_its_input() -> None:
    check = (
        'STDIN = "500\\n365\\n"\n\n\n'
        "def check_free(solution, stdout):\n"
        '    """szabad hely"""\n'
        "    assert solution.szabad == 135, solution.szabad\n"
    )
    ok = checks.run_checks(check, "meret = int(input())\nfoglalt = int(input())\nszabad = meret - foglalt\n")
    assert ok["passed"] is True, ok


def test_trace_shows_which_names_share_one_list() -> None:
    t = trace.trace(
        "a = [1]\nb = a\nc = a[:]\n\ndef add(items):\n    items.append(2)\n\nadd(b)\nn = 1\nm = n\nprint(a, c)\n"
    )
    last = t["steps"][-1]["locals"]
    assert last["a"]["same"] == ["b"]
    assert last["b"]["same"] == ["a"]
    assert "same" not in last["c"], "an equal copy is another list"
    assert "same" not in last["m"], "sharing a number has no visible effect"
    inside = next(s for s in t["steps"] if s["function"] == "add" and s["event"] == "line")
    assert inside["locals"]["items"]["same"] == ["a", "b"]
    assert inside["globals"]["a"]["same"] == ["b", "items"]


def test_trace_reads_stdin() -> None:
    data = trace.trace("x = input()\nprint(x * 2)\n", stdin="ab\n")
    assert data["stdout"] == "abab\n"


def _message(check: str, program: str) -> str | None:
    """What the check says about the program; ``None`` if it passes."""
    r = checks.run_checks(f"def check_it(solution, stdout):\n    {check}\n", program)["checks"][0]
    return None if r["passed"] else str(r["message"])


def test_a_result_noted_in_a_comment_is_not_typed_in() -> None:
    """Comments that named the expected result failed a right program (casebook C063)."""
    check = "assert not typed_in(150), 'beírt'"
    assert _message(check, "print(100 + 50)  # 150 lesz\n") is None
    for typed in ("print(150)\n", "print(1_50)\n", "print('150 GB')\n"):
        assert _message(check, typed) == "beírt"
    assert _message(check, "print('1500', 2150)\n") is None


def test_a_shown_value_needs_its_sign_its_unit_and_its_label() -> None:
    check = "shows(stdout, '73.0', 'a lemez foglaltsága', ('%',), ('lemez',), ('memória',))"
    for right in (
        "Lemez: 73.0%\nMemória: 70.0%",
        "73,0 % lemez, 70.0 % memória",
        "Memória 70.0 %, lemez 73.0 %",
        "Lemez\n  foglalt: 73.0 %",
    ):
        assert _message(check, f"print({right!r})\n") is None, right
    assert "mértékegysége" in str(_message(check, "print('Lemez: 73.0')\n"))
    assert "mire vonatkozik" in str(_message(check, "print('Memória: 73.0%, lemez: 70.0%')\n"))
    assert "Az előjele rossz" in str(_message(check, "print('Lemez: -73.0%')\n"))


def test_a_rounded_number_shows_as_many_places_as_it_knows() -> None:
    for shown, right in (("33", True), ("33.3", True), ("33.33", True), ("33.0", False), ("34", False)):
        assert (_message(f"assert rounds_to('{shown}', 100 / 3), 'nem'", "") is None) is right, shown


def test_a_check_may_say_what_it_saw_on_success() -> None:
    r = checks.run_checks("def check_it(solution, stdout):\n    return 'ezt láttam'\n", "")
    assert r["passed"] and r["checks"][0]["message"] == "ezt láttam"


def _messages(check: str, solution: str) -> list[str]:
    r = checks.run_checks(f"def check_it(solution, stdout):\n    {check}\n", solution)
    return [c["message"] for c in r["checks"] if not c["passed"]]


def test_a_prediction_is_answered_without_giving_the_result_away() -> None:
    check = "predicted('a', True, 'a >= jelnek az egyenlőség is elég')"
    assert _messages(check, "a = True\n") == []
    assert _messages(check, "a = '?'\n") == ["ide még nem írtál választ: a"]
    assert _messages(check, "a = False\n") == ["a: a >= jelnek az egyenlőség is elég"]
    assert "idézőjel nélkül" in _messages(check, "a = 'True'\n")[0]
    assert _messages(check, "a = 1\n") != [], "1 == True in Python, but it is not the answer to the question"


def test_a_decision_is_one_message_however_it_is_spaced() -> None:
    check = "decides(stdout, 'Nem fér el.', ('Fér el.', 'Nem fér el.'), '5 GB')"
    assert _messages(check, "print('nem  fér el')\n") == []
    assert _messages(check, "print('Fér el.')\n") == ["5 GB: ezt vártam: 'Nem fér el.', de ez jött: 'Fér el.'"]
    assert _messages(check, "pass\n") == ["5 GB: ezt vártam: 'Nem fér el.', de ez jött: ''"]
    both = "decides(stdout, 'Indul.', ('Indul.', 'Vár.'), '3 óra')"
    assert "egyszerre több válasz" in _messages(both, "print('Indul.')\nprint('Vár.')\n")[0]


def test_a_view_shows_a_line_with_the_values_after_it() -> None:
    """Python reports a line before it runs; shown like that, a value seemed to come from the next line (C068)."""
    t = trace.trace("a = 2\na = a * 3\n")
    first, second = t["views"]
    assert (first["line"], first["locals"]["a"]["repr"], first["before"]) == (1, "2", {})
    assert (second["line"], second["locals"]["a"]["repr"], second["before"]) == (2, "6", {"a": "2"})
    assert second["rows"] == [{"expr": "2 * 3", "value": "6"}]


def test_a_line_is_shown_operation_by_operation() -> None:
    t = trace.trace('sz = "443"\nport = int(sz) if sz.isdecimal() else -1\n')
    assert t["views"][1]["rows"] == [
        {"expr": "'443'.isdecimal()", "value": "True"},
        {"expr": "int('443')", "value": "443"},
        {"expr": "443 if True else -1", "value": "443"},
        {"skipped": "-1", "why": "if"},
    ]
    t = trace.trace("x = -3\ny = (x + 1) * 2 - x ** 2\n")
    assert [r["expr"] for r in t["views"][1]["rows"]] == ["-3 + 1", "-2 * 2", "(-3) ** 2", "-4 - 9"]


def test_a_part_left_out_is_named_with_its_reason() -> None:
    t = trace.trace('meret = 0\nif meret > 0 and 9 / meret > 1:\n    print("sok")\nelse:\n    print("kevés")\n')
    decision = t["views"][1]
    assert decision["rows"][-1] == {"skipped": "9 / meret > 1", "why": "and"}
    assert decision["test"] is False and decision["skip"] == [3, 3]
    t = trace.trace("a = 5\nif a > 1:\n    b = 1\nelif a > 2:\n    b = 2\nelse:\n    b = 3\n")
    assert t["views"][1]["skip"] == [4, 7]


def test_the_operation_that_failed_is_pointed_at() -> None:
    t = trace.trace("n = 0\nz = 1 + 10 / n\n")
    assert t["views"][-1]["rows"] == [{"expr": "10 / 0", "failed": True}]
    assert t["views"][-1]["exception"].startswith("ZeroDivisionError")


def test_a_call_goes_in_and_comes_back() -> None:
    t = trace.trace("def f(x):\n    return x * 2\n\na = f(3) + 1\n")
    assert [(v["line"], v["phase"]) for v in t["views"]] == [(1, "whole"), (4, "into"), (2, "whole"), (4, "back")]
    assert t["views"][2]["value"]["repr"] == "6"
    assert t["views"][3]["rows"] == [{"expr": "f(3)", "value": "6"}, {"expr": "6 + 1", "value": "7"}]


def test_a_long_recording_arrives_whole() -> None:
    """The recording was cut like the output of a program, so 20 examples could not be stepped through (C067)."""
    t = trace.trace("sor = []\nfor i in range(200):\n    sor.append(i * 1000)\nprint(len(sor))\n")
    assert t["error"] is None and t["stdout"] == "200\n"
    assert len(json.dumps(t["steps"])) > 64_000


def test_watching_a_program_does_not_change_it() -> None:
    """Every example behaves the same when it is stepped through. QA has compared the same outputs with a plain run."""
    programs = []
    for file in sorted((Path(__file__).parents[1] / "content" / "packs").glob("*/*/chapter.md")):
        code = [n for n in parse_chapter(file.read_text(encoding="utf-8")).body.walk() if n.type == "code"]
        text = {(n.attrs["lang"], n.attrs["params"].get("for")): n.text or "" for n in code}
        for n in code:
            p = n.attrs["params"]
            shown = text.get(("output", p.get("id")))
            if n.attrs["lang"] == "python" and p.get("id") and shown is not None:
                stdin = text.get(("stdin", p["id"]), "")
                near = files.beside(code, file.parent, p)
                programs.append((f"{file.parent.name} {p['id']}", n.text or "", stdin, near, shown, p.get("expect")))
    assert len(programs) > 200

    def differs(program: tuple[str, str, str, dict[str, str | bytes], str, str | None]) -> str | None:
        name, code, stdin, near, shown, expect = program
        t = trace.trace(code, stdin=stdin, files=near)
        if t["truncated"]:  # the recording ends early: what the program printed until then is still the same
            return None if shown.startswith(t["stdout"].rstrip()) else f"{name}: cut, {t['stdout'][-80:]!r}"
        error = (t["error"] or {}).get("type")
        said = shown.partition(":")[0].rstrip()
        if error == "SystemExit":  # what the reader sees is the text alone
            error = t["error"]["message"].partition(":")[0]
        else:  # Python puts the module before the name: json.decoder.JSONDecodeError
            said = said.rpartition(".")[2]
        same = error == said if expect == "error" else (error, t["stdout"].rstrip()) == (None, shown.rstrip())
        return None if same else f"{name}: {error} {t['stdout'][-80:]!r}"

    with ThreadPoolExecutor(max_workers=4) as pool:
        assert [d for d in pool.map(differs, programs) if d] == []


def test_a_condition_is_one_step_even_when_both_sides_are_asked() -> None:
    """Python reports the line again where the sides of an ``or`` meet; it was shown as a second, empty decision."""
    code = "a = 2\nif a == 1 or a == 2:\n    print([n for n in (1, 2)])\nfor x in (1, 2): a += x\n"
    views = trace.trace(code)["views"]
    assert [v["line"] for v in views] == [1, 2, 3, 4, 4, 4]
    assert views[1]["rows"] == [
        {"expr": "2 == 1", "value": "False"},
        {"expr": "2 == 2", "value": "True"},
        {"expr": "False or True", "value": "True"},
    ]


def decision(code: str) -> tuple[object, object]:
    view = next(v for v in trace.trace(code)["views"] if v.get("kind") in ("if", "while"))
    return view.get("test"), view.get("skip")


def test_a_condition_is_judged_as_a_whole() -> None:
    """A list was not watched, only the zero in it, so a branch that ran was shown as skipped (C080)."""
    rest = ':\n    print("igaz")\nelse:\n    print("hamis")'
    for condition, answer in (
        ("[x]", True),
        ("(x, x)", True),
        ("{x: x}", True),
        ("{x}", True),
        ("[]", False),
        ("[n for n in [x]]", True),
        ("(n := x)", False),
        ("not [x]", False),
        ("x or [x]", True),
        ("[x] and x", False),
        ("(5 if x else [x])", True),
        ("lambda: x", True),
    ):
        assert decision(f"x = 0\nif {condition}{rest}") == (answer, [4, 5] if answer else [3, 3]), condition


def test_a_list_added_to_a_list_is_shown_as_a_list() -> None:
    """It said ``[1] + 5 = [1, 5]``, which is an error in Python (C080)."""
    rows = trace.trace("a = [1]\nn = 5\na += [n]\n")["views"][2]["rows"]
    assert rows == [{"expr": "[1] + [5]", "value": "[1, 5]"}]


def test_the_failed_part_is_found_anywhere_in_the_line() -> None:
    rows = trace.trace("a = 0\nx = [a + 1, 5 / a]\n")["views"][1]["rows"]
    assert rows == [{"expr": "0 + 1", "value": "1"}, {"expr": "5 / 0", "failed": True}]
    rows = trace.trace("s = ''\nn = int(s and s.strip())\n")["views"][1]["rows"]
    assert rows[0] == {"expr": "'' and s.strip()", "value": "''"}
    assert rows[-1] == {"expr": "int('')", "failed": True}


def test_an_object_is_asked_as_often_as_without_watching() -> None:
    """``__bool__``, ``__repr__`` and methods may do something: being watched must not repeat or break it (C080)."""
    jel = """class Jel:
    def __init__(self, nev, jo):
        self.nev = nev
        self.jo = jo
    def __bool__(self):
        print("kérdés", self.nev)
        return self.jo
    def __repr__(self):
        print("kiírás", self.nev)
        return self.nev
    def __titok(self):
        return self.jo
    def titok(self):
        return self.__titok()
i, h = Jel("i", True), Jel("h", False)
"""
    expressions = ("i", "h", "not h", "i and h", "h and i", "h or i", "not (h and i)", "(h or h) and i", "i.titok()")
    expressions += ("(h and i) or i", "i if h else h", "not (i if (h or i) else h)", "h or (i and not h)", "[h] and h")
    programs = [f"{jel}if {e}:\n    print(1)\nelse:\n    print(0)\n" for e in expressions]
    programs += [f"{jel}while {e}:\n    print(1)\n    break\n" for e in expressions]
    programs += [f"{jel}x = {e}\nprint(type(x))\nprint(x)\n" for e in expressions]

    def outputs(code: str) -> tuple[str, str]:
        t = trace.trace(code)
        assert t["error"] is None, code
        assert "__repr__" not in {v["function"] for v in t["views"]} or "print(x)" in code
        return t["stdout"], sandbox.run_code(code, 5).stdout

    with ThreadPoolExecutor(max_workers=4) as pool:
        for code, (watched, alone) in zip(programs, pool.map(outputs, programs), strict=True):
            assert watched == alone, code
