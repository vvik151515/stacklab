"""Work in the learner's own folder and terminal (ADR 0029)."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

from stacklab.core.parse import parse_chapter
from stacklab.lab import folder, terminal
from stacklab.qa import runner

CHECK = '''def check_greets(folder):
    """köszön"""
    out = folder.run("szia.py").out
    assert out == "Szia!\\n", f"a kiírás Szia! legyen, de ez lett: {out!r}"


def check_saved(folder):
    """a program elmentett változata megvan"""
    folder.need_repo()
    assert folder.git("log", "--format=%s") == "Első változat"
'''
REFERENCE = 'folder.write("szia.py", \'print("Szia!")\')\nfolder.git("init")\nfolder.commit("Első változat")\n'
windows = pytest.mark.skipif(sys.platform != "win32", reason="the chapters show Windows PowerShell")


def test_the_checks_run_on_a_copy(tmp_path: Path) -> None:
    folder.build(REFERENCE, tmp_path)
    (tmp_path / "szia.py").write_text('open("nyom.txt", "w").close()\nprint("Szia!")\n', encoding="utf-8")
    before = sorted(p.name for p in tmp_path.iterdir())
    assert folder.run_checks(CHECK, tmp_path)["passed"]
    assert sorted(p.name for p in tmp_path.iterdir()) == before == [".git", "szia.py"]


def test_the_same_work_is_recognised(tmp_path: Path) -> None:
    """Handing in an unchanged folder again must not look like new work (C082)."""
    first, second = tmp_path / "a", tmp_path / "b"
    for place in (first, second):
        folder.build(REFERENCE, place)
    before = folder.run_checks(CHECK, first)["work"]
    assert str(tmp_path) not in before
    (first / "__pycache__").mkdir()
    (first / "__pycache__" / "szia.pyc").write_bytes(b"1")
    (first / ".git" / "index").touch()
    assert folder.run_checks(CHECK, first)["work"] == before, "running it or looking at it changes nothing"
    assert folder.run_checks(CHECK, second)["work"] != before, "made again in another folder"
    folder.build('folder.write("jegyzet.txt", "1")', first)
    assert folder.run_checks(CHECK, first)["work"] != before


def test_a_passed_check_may_say_what_it_saw(tmp_path: Path) -> None:
    result = folder.run_checks("def check_it(folder):\n    return 'ezt láttam'\n", tmp_path)
    assert result["passed"] and result["checks"][0]["message"] == "ezt láttam"


def test_a_failed_check_tells_the_learner_why(tmp_path: Path) -> None:
    result = folder.run_checks(CHECK, tmp_path)
    assert not result["passed"]
    assert result["checks"][0]["message"] == "nincs ilyen program a mappában: szia.py"
    assert "nem Git-repó" in result["checks"][1]["message"]


def test_a_repository_above_the_folder_does_not_count(tmp_path: Path) -> None:
    folder.build(REFERENCE, tmp_path)
    folder.build('folder.write("szia.py", "print(1)")', tmp_path / "belso")
    assert "nem Git-repó" in folder.run_checks(CHECK, tmp_path / "belso")["checks"][1]["message"]


@pytest.mark.parametrize(
    ("text", "part"), [("", "teljes elérési út"), ("projekt", "relatív"), (Path(sys.prefix).anchor, "meghajtó")]
)
def test_a_path_that_cannot_be_a_project_is_refused(text: str, part: str) -> None:
    with pytest.raises(folder.FolderError, match=part):
        folder.learner_path(text)


def test_a_pasted_path_may_have_quotation_marks(tmp_path: Path) -> None:
    assert folder.learner_path(f' "{tmp_path}" ') == tmp_path


def test_a_huge_folder_is_refused_and_an_environment_is_skipped(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(folder, "MAX_FILES", 2)
    (tmp_path / "a" / ".venv").mkdir(parents=True)
    for n in range(4):
        (tmp_path / "a" / ".venv" / f"{n}.py").touch()
    folder.snapshot(tmp_path / "a", tmp_path / "copy")
    assert not (tmp_path / "copy" / ".venv").exists()
    for n in range(3):
        (tmp_path / "a" / f"{n}.py").touch()
    result = folder.run_checks(CHECK, tmp_path / "a")
    assert not result["loaded"] and "túl nagy" in result["load_error"]["message"]


def test_the_starting_folder_never_writes_over_the_learners_files(tmp_path: Path) -> None:
    made = folder.create_start(REFERENCE, str(tmp_path / "uj"))
    assert (made / "szia.py").is_file() and (made / ".git").is_dir()
    (made / "szia.py").write_text("sajat = 1\n", encoding="utf-8")
    with pytest.raises(folder.FolderError, match="nem üres"):
        folder.create_start(REFERENCE, str(made))
    assert (made / "szia.py").read_text(encoding="utf-8") == "sajat = 1\n"
    with pytest.raises(folder.FolderError, match="szülőmappa"):
        folder.create_start(REFERENCE, str(tmp_path / "nincs" / "uj"))


def test_the_history_a_script_builds_is_always_the_same(tmp_path: Path) -> None:
    show = 'folder.write("ki.txt", folder.git("log", "--format=%H %an"))\n'
    folder.build(REFERENCE + show, tmp_path / "a")
    folder.build(REFERENCE + show, tmp_path / "b")
    first = (tmp_path / "a" / "ki.txt").read_text(encoding="utf-8")
    assert first == (tmp_path / "b" / "ki.txt").read_text(encoding="utf-8")
    assert first.endswith(" Minta Anna\n")


def test_qa_tries_every_sample_of_a_folder_exercise(tmp_path: Path) -> None:
    (tmp_path / "checks").mkdir()
    files = {"gy.py": CHECK, "gy_ref.py": REFERENCE, "gy_wrong_nothing.py": 'folder.write("szia.py", "print(1)")'}
    for name, text in files.items():
        (tmp_path / "checks" / name).write_text(text, encoding="utf-8")
    assert runner.check_folder_exercise("gy", "gy", None, tmp_path) == []
    (tmp_path / "checks" / "gy_wrong_right.py").write_text(REFERENCE, encoding="utf-8")
    (tmp_path / "start").mkdir()
    (tmp_path / "start" / "kesz.py").write_text(REFERENCE, encoding="utf-8")
    (tmp_path / "checks" / "gy_wrong_right.py").write_text("", encoding="utf-8")
    (tmp_path / "checks" / "gy_ref.py").write_text("", encoding="utf-8")
    problems = runner.check_folder_exercise("gy", "gy", "kesz", tmp_path)
    assert any("gy_wrong_right.py passes" in p for p in problems)
    assert any("starting folder already passes" in p for p in problems)


@pytest.mark.parametrize(
    ("expected", "actual", "same"),
    [
        (["Szia"], ["Szia"], True),
        (["Szia"], ["Szia", "még valami"], False),
        ([], [], True),
        ([], ["váratlan"], False),
        (["[main …] Első"], ["[main 12ab34f] Első"], True),
        (["eleje", "…", "vége"], ["eleje", "a", "", "b", "vége"], True),
        (["eleje", "…", "vége"], ["eleje", "vége"], True),
        (["eleje", "…", "vége"], ["eleje", "a"], False),
    ],
)
def test_an_ellipsis_stands_for_what_differs(expected: list[str], actual: list[str], same: bool) -> None:
    assert terminal.matches(expected, actual) is same


@windows
def test_a_terminal_block_is_replayed_with_the_blocks_before_it(tmp_path: Path) -> None:
    chapter = """
```python id=ex1 level=1
print("Szia, őr!")
```

```terminal id=t1 level=1 files="szia.py=ex1"
> mkdir proba | Out-Null
> cd proba
> pwd
…
…\\tanulas\\proba
```

```terminal id=t2 level=1 after=t1
> python szia.py
…can't open file '…\\\\tanulas\\\\proba\\\\szia.py': [Errno 2] No such file or directory
> cd ..
> python szia.py
Szia, őr!
```

```terminal id=t3 level=1
> python --version
Python 2
```
"""
    runs = {r.id: r.problem for r in runner.run_terminals(parse_chapter(chapter).body.walk(), tmp_path)}
    assert runs["t1"] == "" and runs["t2"] == ""
    assert "expected ['Python 2'], got ['Python 3" in runs["t3"]
