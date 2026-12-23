"""Files next to a program: given ones, and those it writes (ADR 0035)."""

from __future__ import annotations

from pathlib import Path

import pytest

from stacklab.core import files
from stacklab.core.parse import parse_chapter
from stacklab.lab import checks, errors, sandbox, trace
from stacklab.learning import situations
from stacklab.qa import runner

CHAPTER = """
```file name=naplo/be.log for="ex1 gy-a" newline=crlf
web01 ok
```

```file name=regi.txt for=ex1 encoding=cp1250
őr
```

```python id=ex1 level=1
with open("naplo/be.log", encoding="utf-8") as f:
    sor = f.readline()
with open("ki.txt", "w", encoding="utf-8") as f:
    f.write(sor.upper())
```

```file name=ki.txt after=ex1
WEB01 OK
```
"""


def _nodes(text: str = CHAPTER) -> list:  # type: ignore[type-arg]
    return list(parse_chapter(text).body.walk())


def test_a_file_reaches_the_program_byte_by_byte() -> None:
    given = files.given(_nodes(), "ex1")
    assert given == {"naplo/be.log": b"web01 ok\r\n", "regi.txt": "őr\n".encode("cp1250")}
    code = 'print(open("naplo/be.log", "rb").read(), open("regi.txt", "rb").read())'
    assert sandbox.run_code(code, 5, data=given).stdout.split() == ["b'web01", "ok\\r\\n'", "b'\\xf5r\\n'"]
    assert set(files.given(_nodes(), "gy-a")) == {"naplo/be.log"}


def test_a_run_tells_which_files_changed() -> None:
    code = (
        "from pathlib import Path\n"
        'Path("uj.txt").write_bytes(b"\\xf5")\nPath("a.txt").write_text("2")\nPath("b.txt").unlink()\nPath("c.txt").read_text()'
    )
    done = sandbox.run_code(code, 5, data={"a.txt": "1", "b.txt": "1", "c.txt": "1"})
    seen = [(w["name"], w["state"], w["text"]) for w in done.written]
    assert seen == [("a.txt", "changed", "2"), ("uj.txt", "new", "ő"), ("b.txt", "deleted", "")]
    assert done.written[1]["encoding"] == "cp1250"


def test_qa_compares_the_written_file() -> None:
    (run,) = runner.run_examples(_nodes())
    assert run.passed, run.problem
    (run,) = runner.run_examples(_nodes(CHAPTER.replace("WEB01 OK", "WEB01")))
    assert "ki.txt after the run differs" in run.problem
    (run,) = runner.run_examples(_nodes(CHAPTER.replace("name=ki.txt after", "name=mas.txt after")))
    assert "did not write it" in run.problem


def test_the_steps_are_recorded_with_the_files_there() -> None:
    code = 'with open("a.txt", encoding="utf-8") as be:\n    sorok = be.readlines()\nprint(len(sorok))\n'
    assert trace.trace(code, files={"a.txt": "1\n2\n"})["stdout"] == "2\n"


@pytest.mark.parametrize(
    ("block", "what"),
    [
        ("name=../a.txt for=ex1", "relative path"),
        ("name=main.py for=ex1", "relative path"),
        ("name=a.txt for=ex9", "nothing has the id ex9"),
        ("name=a.txt", "either for="),
        ("name=regi.txt for=ex1", "given twice"),
        ("name=a.txt for=ex1 encoding=semmi", "unknown encoding"),
        ("name=a.txt for=ex1 newline=cr", "newline=cr"),
        ("name=a.txt for=ex1 encoding=ascii", "ascii"),
    ],
)
def test_a_wrong_file_block_is_reported(block: str, what: str) -> None:
    nodes = _nodes(CHAPTER + f"\n```file {block}\nű\n```\n")
    assert [p for _, p in files.problems(nodes, {"ex1", "gy-a"}, {"ex1"}) if what in p]


def test_a_check_gives_the_program_other_files() -> None:
    check = '''
def check_masol(solution, stdout):
    """Átmásolja"""
    out, after = with_files({"be.txt": "a\\r\\nb", "regi.txt": b"\\xf5"})
    assert after == {"be.txt": "a\\r\\nb", "ki.txt": "a\\r\\nb"}, after
    assert out == "2\\n", out
'''
    good = 'adat = open("be.txt", "rb").read()\nopen("ki.txt", "wb").write(adat)\nprint(len(adat.split()))\n'
    assert checks.run_checks(check, good, data={"be.txt": "x y"})["passed"]
    wrong = checks.run_checks(check, good.replace('"wb").write(adat)', '"wb").write(b"\\xf5")'), data={"be.txt": "x y"})
    assert "nem UTF-8" in wrong["checks"][0]["message"]


def test_safe_names() -> None:
    assert files.safe("naplok/2027-03-01.log")
    bad = ("", "a", "/a.txt", "a/../b.txt", "c" + ":/a.txt", "a\\b.txt", "solution.py", "./a.txt")
    assert not [name for name in bad if files.safe(name)]


def test_the_sandbox_keeps_line_endings(tmp_path: Path) -> None:
    (tmp_path / "data").mkdir()
    (tmp_path / "data" / "x.csv").write_bytes(b"a;1\nb;2\r\n")
    assert sandbox.chapter_data(tmp_path, "data/x.csv") == {"data/x.csv": b"a;1\nb;2\r\n"}


STOPS = """
try:
    with open("be.txt", encoding="utf-8") as f:
        print(f.read().strip())
except FileNotFoundError:
    raise SystemExit("Nincs be.txt.")
"""


def test_a_check_sees_how_the_program_ended() -> None:
    """A message that is only printed is not a stop, and a stop nobody asked for is a failure with its reason."""
    check = '''
def check_end(solution, stdout):
    """hiányzó fájlnál leáll"""
    assert ends_with({"be.txt": "a"}) == ("a\\n", {"be.txt": "a"}, "")
    out, _, left = ends_with({})
    assert (out, left) == ("", "Nincs be.txt."), (out, left)


def check_plain(solution, stdout):
    """más feladatban a leállás hiba"""
    with_files({})
'''
    ended, plain = checks.run_checks(check, STOPS, data={"be.txt": "x"})["checks"]
    assert ended["passed"], ended
    assert not plain["passed"] and "leállt ezzel: Nincs be.txt." in plain["message"]
    printed = checks.run_checks(check, STOPS.replace("raise SystemExit", "print"), data={"be.txt": "x"})
    assert not printed["checks"][0]["passed"]


def test_a_situation_compares_how_the_program_ended() -> None:
    job = {"mode": "each", "case": {"files": {}}, "programs": [STOPS, STOPS.replace("raise SystemExit", "print")]}
    (stopped, printed), _ = situations.run_job(job, 10)
    assert (stopped["error"], stopped["stop"], stopped["out"]) == (None, "Nincs be.txt.", "")
    assert "stop" not in printed and not situations.same(stopped, printed)
    assert situations.same(stopped, dict(stopped))


def test_the_file_errors_of_chapter_20_are_explained() -> None:
    for name in ("FileNotFoundError", "FileExistsError", "PermissionError", "UnicodeDecodeError"):
        assert errors.explain_stderr(f"Traceback ...\n{name}: x")


def test_the_checks_also_run_for_a_program_that_stops_on_its_own_files() -> None:
    check = (
        "def check_stop(solution, stdout):\n    assert ends_with({})[2] and solution.before == 1 and 'egy' in stdout\n"
    )
    done = checks.run_checks(check, "before = 1\nprint('egy')\nraise SystemExit('vége')\n")
    assert done["loaded"] and done["passed"], done


def test_a_function_that_has_to_refuse_its_data_is_a_result() -> None:
    raising = "def f(x):\n    if x < 0:\n        raise ValueError(x)\n    return x\n"
    programs = [raising, raising.replace("raise ValueError(x)", "return None"), raising.replace("Value", "Type")]
    (right, silent, other), _ = situations.run_job(
        {"mode": "each", "case": {"call": "f(-1)", "raises": "ValueError"}, "programs": programs}, 10
    )
    assert right["value"] == "ValueError kivétel" and not right["error"]
    assert not situations.same(silent, right) and silent["value"] == "None"
    assert not situations.same(other, right) and other["error"]["type"] == "TypeError"
    (unasked,), _ = situations.run_job({"mode": "each", "case": {"call": "f(-1)"}, "programs": [raising]}, 10)
    assert unasked["error"]["type"] == "ValueError"
