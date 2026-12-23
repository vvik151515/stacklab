"""M11 QA runner: examples run in isolation, outputs and evidence are checked, results go stale."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

import pytest

from stacklab import registry
from stacklab.cli import main
from stacklab.core.parse import parse_chapter
from stacklab.core.validate import Context, validate_chapter
from stacklab.qa import exercises, mutants, runner
from stacklab.qa.evidence import offline_excerpt_problem

REPO = Path(__file__).resolve().parents[1]
FIXTURE = Path(__file__).parent / "fixtures" / "standard" / "P"
REG = registry.load(REPO / "content")


@pytest.fixture
def pack(tmp_path: Path) -> Path:
    shutil.copytree(FIXTURE, tmp_path / "P")
    return tmp_path / "P"


def _edit(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert old in text, old
    path.write_text(text.replace(old, new), encoding="utf-8")


def _verify(pack: Path) -> runner.QAResult:
    return runner.verify(REG.chapter("P1"), pack / "P1", REG, REPO, timeout=20)


def _runs(md: str, timeout: float = 20) -> list[runner.ExampleRun]:
    return runner.run_examples(parse_chapter(md).body.walk(), timeout)


def test_complete_chapter_passes_every_dimension_it_decides(pack: Path) -> None:
    result = _verify(pack)
    assert result.ok, runner.format_report(result)
    assert [r.passed for r in result.examples] == [True, True, True]
    assert {"code_examples", "source_verification", "theory", "qa_report"} <= set(result.dimensions)
    assert "independent_review" not in result.dimensions  # recorded by its own step


def test_wrong_expected_output_fails_code_examples(pack: Path) -> None:
    _edit(pack / "P1" / "chapter.md", "```output for=ex3\n10\n```", "```output for=ex3\n20\n```")
    result = _verify(pack)
    entry = result.dimensions["code_examples"]
    assert entry["state"] == "failed"
    assert "output differs: expected '20', got '10'" in entry["reasons"][0]


def test_run_evidence_follows_the_example(pack: Path) -> None:
    _edit(pack / "P1" / "chapter.md", "print(2**100)", "print(2**100 + 1)")
    _edit(pack / "P1" / "claims.yaml", "excerpt_sha256: c9", "excerpt_sha256: 00")  # leave only run evidence
    result = _verify(pack)
    reasons = result.dimensions["source_verification"]["reasons"]
    assert "claim c-int: run evidence: example ex2 did not pass" in reasons
    assert "claim c-int: no AI-independent evidence confirmed by this run" in reasons


def test_expect_error_compares_the_exception_line() -> None:
    md = (
        "# t\n\ntext\n\n```python id=e1 expect=error\nprint(Type(5))\n```\n\n"
        "```output for=e1\nNameError: name 'Type' is not defined. Did you mean: 'type'?\n```\n"
    )
    [run] = _runs(md)
    assert run.passed, run.problem
    [run] = _runs(md.replace("print(Type(5))", "print(type(5))"))
    assert not run.passed
    assert "expected an error" in run.problem


def test_failing_example_reports_the_exception() -> None:
    [run] = _runs("# t\n\ntext\n\n```python id=e1\n1 / 0\n```\n")
    assert not run.passed
    assert run.problem == "failed: ZeroDivisionError: division by zero"


def test_timeout_stops_the_example() -> None:
    [run] = _runs("# t\n\ntext\n\n```python id=e1\nwhile True:\n    pass\n```\n", timeout=1)
    assert not run.passed
    assert run.problem == "timed out after 1 s"


def test_example_runs_isolated(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("STACKLAB_TEST_SECRET", "x")
    code = "import os, sys\nprint(sorted(os.listdir('.')), 'STACKLAB_TEST_SECRET' in os.environ, sys.flags.isolated)"
    [run] = _runs(f"# t\n\ntext\n\n```python id=e1\n{code}\n```\n")
    assert run.passed, run.problem
    assert run.stdout.strip() == "['main.py'] False 1"


def test_not_runnable_blocks_are_skipped() -> None:
    assert _runs("# t\n\ntext\n\n```python runnable=false\nfor x in ...:\n```\n") == []


def test_output_block_must_name_an_example(tmp_path: Path) -> None:
    md = (
        "---\nid: P1\ntitle: a\ntitle_en: a\n---\n# t\n\ntext\n\n"
        "```output for=nope\n1\n```\n\n```python expect=maybe\nx = 1\n```\n"
    )
    found = [str(p) for p in validate_chapter(parse_chapter(md), "P1", tmp_path / "P1", Context(repo_root=REPO))]
    assert any("output for=nope: no python example with that id" in f for f in found)
    assert any("expect= must be ok or error" in f for f in found)


def test_recorded_result_counts_until_the_content_changes(pack: Path) -> None:
    runner.write(_verify(pack), pack / "P1")
    status = json.loads((pack / "P1" / "qa" / "status.json").read_text(encoding="utf-8"))
    assert status["dimensions"]["code_examples"]["state"] == "done"
    assert (pack / "P1" / "qa" / "runs.json").is_file()

    def state() -> registry.State:
        [st] = [s for s in registry.compute(REG, {"P": pack}, level="v0.2") if s.chapter.id == "P1"]
        return st.states["code_examples"]

    assert state() == registry.State.DONE
    _edit(pack / "P1" / "chapter.md", "A név és az érték kapcsolata.", "A név és az érték viszonya.")
    assert state() == registry.State.STALE


def test_cli_qa_run(pack: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    cfg = pack.parent / "config.toml"
    cfg.write_text('[packs]\nP = "P"\n', encoding="utf-8")
    monkeypatch.setenv("STACKLAB_CONFIG", str(cfg))
    assert main(["qa", "run", "P1", "--no-write"]) == 0
    out = capsys.readouterr().out
    assert "examples: 3/3 passed" in out
    assert out.strip().endswith("qa P1: OK")
    assert not (pack / "P1" / "qa").exists()


def test_offline_excerpt_is_checked_against_installed_docs() -> None:
    ok = "Division of integers yields a float, while floor division of integers results in an integer;"
    assert offline_excerpt_problem("pydoc:binary", ok) is None
    assert offline_excerpt_problem("pydoc:binary", "Division   of integers\n yields a float") is None
    assert "does not occur" in str(offline_excerpt_problem("pydoc:binary", "Division of integers yields an int"))
    assert "no topic" in str(offline_excerpt_problem("pydoc:nope", ok))
    assert "unknown offline source" in str(offline_excerpt_problem("web:x", ok))
    assert offline_excerpt_problem("builtin:round", "The return value is an integer if ndigits is omitted") is None
    assert "no built-in" in str(offline_excerpt_problem("builtin:nope", ok))
    assert offline_excerpt_problem("builtin:str.find", "Return -1 on failure.") is None
    assert "no built-in" in str(offline_excerpt_problem("builtin:str.nope", ok))


def test_stdin_block_feeds_input() -> None:
    md = (
        "# t\n\ntext\n\n```python id=ex1 level=1\nnev = input('Szerver: ')\nprint(nev.upper())\n```\n\n"
        "```stdin for=ex1\nweb01\n```\n\n```output for=ex1\nSzerver: WEB01\n```\n"
    )
    runs = _runs(md)
    assert [(r.id, r.passed, r.problem) for r in runs] == [("ex1", True, "")]


def test_stdin_block_must_name_an_example(tmp_path: Path) -> None:
    md = "---\nid: P1\ntitle: a\ntitle_en: a\n---\n# t\n\ntext\n\n```stdin for=nope\n1\n```\n"
    found = [str(p) for p in validate_chapter(parse_chapter(md), "P1", tmp_path / "P1", Context(repo_root=REPO))]
    assert any("stdin for=nope: no python example with that id" in f for f in found)


def test_expect_error_example_may_be_a_syntax_error(tmp_path: Path) -> None:
    md = (
        "# t\n\ntext\n\n```python id=e1 expect=error\nif 1 > 0:\nprint('x')\n```\n\n"
        "```output for=e1\nIndentationError: expected an indented block after 'if' statement on line 1\n```\n"
    )
    [run] = _runs(md)
    assert run.passed, run.problem


def test_word_output_is_checked(pack: Path) -> None:
    assert _verify(pack).dimensions["output_word"]["state"] == "done"
    (pack / "P1" / "nev-ertek.png").unlink()
    dim = _verify(pack).dimensions["output_word"]
    assert dim["state"] == "failed"
    assert any("no PNG copy" in r for r in dim["reasons"])


def test_a_project_check_must_reject_the_previous_chapters_program(tmp_path: Path) -> None:
    for cid in ("P1", "P2"):
        shutil.copytree(FIXTURE / "P1", tmp_path / cid)
    text = (FIXTURE / "P1" / "chapter.md").read_text(encoding="utf-8")
    nodes = parse_chapter(text.replace(":::project id=pj1", ':::project id=pj1 builds_on="P1"')).body.walk()
    problems = exercises.check_exercises(nodes, tmp_path / "P2", 10)
    assert any("P1/projects/monitor.py passes every check" in p for p in problems), problems


@pytest.mark.parametrize(
    ("starter", "problem"),
    [("while True:\n    pass", "does not end by itself"), ("print(2**64)", "already passes every check")],
)
def test_the_starting_code_is_run_too(tmp_path: Path, starter: str, problem: str) -> None:
    """A learner runs it before changing anything; an endless loop there looks like a broken app."""
    shutil.copytree(FIXTURE / "P1", tmp_path / "P1")
    checks = tmp_path / "P1" / "checks"
    checks.mkdir(exist_ok=True)
    (checks / "power.py").write_text(
        "def check_value(solution, stdout):\n    assert stdout.strip() == str(2**64)\n", encoding="utf-8"
    )
    text = (FIXTURE / "P1" / "chapter.md").read_text(encoding="utf-8")
    text = text.replace(":::exercise id=gy1 objective=o2", ":::exercise id=gy1 objective=o2 check=power")
    nodes = parse_chapter(f"{text}\n\n```python starter=gy1\n{starter}\n```\n").body.walk()
    problems = exercises.check_exercises(nodes, tmp_path / "P1", 2)
    assert [p for p in problems if "starting code" in p] == [f"exercise gy1: the starting code {problem}"], problems


@pytest.mark.parametrize(("starter", "problems"), [("while True:\n    pass", 0), ("print(1)", 1)])
def test_a_task_about_an_endless_loop_starts_with_one(tmp_path: Path, starter: str, problems: int) -> None:
    shutil.copytree(FIXTURE / "P1", tmp_path / "P1")
    checks = tmp_path / "P1" / "checks"
    checks.mkdir(exist_ok=True)
    (checks / "power.py").write_text(
        "def check_value(solution, stdout):\n    assert stdout.strip() == str(2**64)\n", encoding="utf-8"
    )
    text = (FIXTURE / "P1" / "chapter.md").read_text(encoding="utf-8")
    text = text.replace(
        ":::exercise id=gy1 objective=o2 kind=program",
        ":::exercise id=gy1 objective=o2 check=power kind=debug endless=true",
    )
    nodes = parse_chapter(f"{text}\n\n```python starter=gy1\n{starter}\n```\n").body.walk()
    found = [p for p in exercises.check_exercises(nodes, tmp_path / "P1", 2) if "starting code" in p]
    assert len(found) == problems, found


LIMIT = "adat = int(input())\nif adat >= 90:\n    print('sok')\nelse:\n    print('jó')\n"


def _limit_chapter(tmp_path: Path, cases: str, **files: str) -> list[str]:
    """The problems of a chapter with one exam, whose check runs the program on the given inputs."""
    checks = tmp_path / "P1" / "checks"
    checks.mkdir(parents=True)
    (checks / "limit.py").write_text(
        'STDIN = "95\\n"\n\n\ndef check_limit(solution, stdout):\n'
        f"    for value, want in {cases}:\n"
        '        assert run_program(f"{value}\\n").strip() == want, value\n',
        encoding="utf-8",
    )
    (checks / "limit_wrong_same.py").write_text("print('sok')\n", encoding="utf-8")
    for name, text in files.items():
        (checks / name.replace("__", ".")).write_text(text, encoding="utf-8")
    md = f":::exam id=v1 check=limit\nHatár.\n:::\n\n:::solution for=v1\n```python id=ex1 level=1\n{LIMIT}```\n:::\n"
    return exercises.check_exercises(parse_chapter(md).body.walk(), tmp_path / "P1", 10)


def test_a_check_must_notice_a_changed_comparison(tmp_path: Path) -> None:
    """31 of 69 changed comparisons went unnoticed, so a mistake at the limit was called right (casebook C047)."""
    loose = _limit_chapter(tmp_path / "a", '((95, "sok"), (10, "jó"))')
    assert loose == ["exercise v1: no check notices this change: adat >= 90 -> adat > 90"]
    assert _limit_chapter(tmp_path / "b", '((90, "sok"), (10, "jó"))') == []


def test_a_changed_comparison_may_be_accepted_with_a_reason(tmp_path: Path) -> None:
    entry = '- program: v1\n  change: "adat >= 90 -> adat > 90"\n  why: {}\n'
    loose, strict = '((95, "sok"), (10, "jó"))', '((90, "sok"), (10, "jó"))'
    assert _limit_chapter(tmp_path / "a", loose, mutants__yaml=entry.format("a 90 nem fordulhat elő")) == []
    assert "why is missing" in _limit_chapter(tmp_path / "b", loose, mutants__yaml=entry.format('""'))[0]
    assert "noticed or does not exist" in _limit_chapter(tmp_path / "c", strict, mutants__yaml=entry.format("régi"))[0]


def test_a_right_program_written_another_way_must_pass(tmp_path: Path) -> None:
    cases = '((90, "sok"), (10, "jó"))'
    other = "print('jó' if int(input()) < 90 else 'sok')\n"
    assert _limit_chapter(tmp_path / "a", cases, limit_ok_short__py=other) == []
    broken = _limit_chapter(tmp_path / "b", cases, limit_ok_short__py="print('jó')\n")
    assert broken and "the right solution limit_ok_short.py fails" in broken[0]


def _changed_need(tmp_path: Path, first: str, then: str, starter: str, extra: str = "") -> list[str]:
    """The problems of a task to change (e1) and one that follows it with a new requirement (e2)."""
    checks = tmp_path / "P1" / "checks"
    checks.mkdir(parents=True)
    for name, want in (("one", "3 alma"), ("two", "3 alma\\n4 alma")):
        (checks / f"{name}.py").write_text(
            f'def check_text(solution, stdout):\n    assert stdout.strip() == "{want}"\n', encoding="utf-8"
        )
        (checks / f"{name}_wrong_empty.py").write_text("print()\n", encoding="utf-8")
    md = (
        ":::exercise id=e1 kind=modify check=one\nÍrd át.\n:::\n\n"
        f"```python starter=e1\n{starter}\n```\n\n```python solves=e1\n{first}\n```\n\n"
        ":::exercise id=e2 check=two follows=e1\nMegváltozott a kérés.\n:::\n\n"
        f"```python solves=e2\n{then}\n```\n\n{extra}"
    )
    return exercises.check_exercises(parse_chapter(md).body.walk(), tmp_path / "P1", 10)


THREE, FOUR = "print('3 alma')", "print('3 alma')\nprint('4 alma')"


def test_a_program_to_change_works_and_the_need_really_changes(tmp_path: Path) -> None:
    assert _changed_need(tmp_path / "a", THREE, FOUR, "print('2 alma')") == []
    broken = _changed_need(tmp_path / "b", THREE, FOUR, "print(alma)")
    assert broken == ["exercise e1: a program to change must work before the change"]
    same = _changed_need(tmp_path / "c", FOUR, FOUR, "print('2 alma')")
    assert "exercise e2: the solution of e1 already passes: nothing has changed" in same


def test_every_solution_shown_for_comparison_is_run(tmp_path: Path) -> None:
    other = '```python solves=e2 alt="Egy sorban"\nprint("{}")\n```\n'
    assert _changed_need(tmp_path / "a", THREE, FOUR, "print('2 alma')", other.format("3 alma\\n4 alma")) == []
    wrong = _changed_need(tmp_path / "b", THREE, FOUR, "print('2 alma')", other.format("4 alma"))
    assert len(wrong) == 1 and "the right solution alt='Egy sorban' fails" in wrong[0], wrong
    lost = _changed_need(tmp_path / "c", THREE, FOUR, "print('2 alma')", other.replace("e2", "e9").format("x"))
    assert lost == ["solves=e9 alt=: no checked exercise with this id"]


def test_every_part_of_a_chained_comparison_is_changed() -> None:
    assert [v.change for v in mutants.variants("jo = 0 <= x < 5\n")] == [
        "0 <= x < 5 -> 0 < x < 5",
        "0 <= x < 5 -> 0 <= x <= 5",
    ]


def test_the_mistakes_beginners_make_are_tried() -> None:
    """Only limits were changed, so a report with a wrong sign or an early round() passed (casebook C063)."""
    source = (
        "a = 5\nb = 3\nnev = input().strip()\nif a and not (b):\n    print(f'{a - b} GB, {a / b * 100:.1f}%', nev)\n"
    )
    changes = {v.change for v in mutants.variants(source)}
    assert changes == {
        "a and (not b) -> a or not b",
        "a and (not b) -> a",
        "a and (not b) -> not b",
        "not b -> b",
        "a - b -> a + b",
        "a - b -> -(a - b)",
        "a / b * 100 -> a / b / 100",
        "a / b * 100 -> round(a / b * 100)",
        "a / b * 100 -> -(a / b * 100)",
        "a / b -> a * b",
        "nev -> -nev",
        "input().strip() -> input()",
    }


def test_a_forgotten_side_is_tried() -> None:
    """A monitor that looked at the disk only passed in three chapters (casebook C081)."""
    source = "def f(a, b):\n    return max(a, b) if a or b else max([a, b])\n\nassert f(1, 2) and f(2, 1)\n"
    changes = [v.change for v in mutants.variants(source)]
    assert sorted(changes) == [
        "a or b -> a",
        "a or b -> a and b",
        "a or b -> b",
        "f(1, 2) and f(2, 1) -> f(1, 2) or f(2, 1)",
        "max(a, b) -> a",
        "max(a, b) -> b",
    ]


def test_trial_calls_and_test_messages_are_not_spoiled() -> None:
    source = "def f(x):\n    return x\n\nassert f(1) == 1, f'{f(1) - 1} lett'\nprint(f(3))\n"
    assert list(mutants.variants(source)) == []


def test_a_part_the_task_does_not_ask_for_may_be_accepted() -> None:
    source = "def f(x):\n    return x + 1\n\nn = 2\nprint(n)\n"
    found = mutants.unnoticed(source, lambda _: True, mutants.Known(parts={"main"}))
    assert found == ["no check notices this change: x + 1 -> x - 1"]
    stale = mutants.unnoticed(source, lambda _: False, mutants.Known(parts={"main"}))
    assert stale == ["checks/mutants.yaml lists a change that is noticed or does not exist: main"]


def test_a_comment_or_another_spelling_must_not_fail(tmp_path: Path) -> None:
    """A right program was refused because a comment named the expected result (casebook C063)."""
    checks = tmp_path / "P1" / "checks"
    checks.mkdir(parents=True)
    body = "    assert solution.gb == 1500, 'számold ki'\n"
    md = (
        ":::exercise id=e1 check=sum\nSzámold ki.\n:::\n\n"
        "```python solves=e1\ngb = 1000 + 500\nprint('összesen', gb)\n```\n"
    )

    def problems(guard: str) -> list[str]:
        (checks / "sum.py").write_text(f"def check_sum(solution, stdout):\n{body}{guard}", encoding="utf-8")
        (checks / "sum_wrong_typed.py").write_text("gb = 3\n", encoding="utf-8")
        return exercises.check_exercises(parse_chapter(md).body.walk(), tmp_path / "P1", 10)

    text = "    assert '1500' not in open(solution.__file__, encoding='utf-8').read(), 'számold ki'\n"
    assert any("only written another way: comments with the expected output" in p for p in problems(text))
    assert not any("another way" in p for p in problems("    assert not typed_in(1500), 'számold ki'\n"))
