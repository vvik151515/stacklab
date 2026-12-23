"""Chapter standards 1 and 2: a complete fixture passes, and each missing element is reported."""

from __future__ import annotations

import dataclasses
import re
import shutil
from pathlib import Path

import pytest

from stacklab import registry
from stacklab.core import standard
from stacklab.core.parse import parse_chapter
from stacklab.core.validate import Context, validate_chapter

REPO = Path(__file__).resolve().parents[1]
FIXTURE = Path(__file__).parent / "fixtures" / "standard" / "P"
REG = registry.load(REPO / "content")


def _run(tmp_path: Path, edit: tuple[str, str] | None = None, chapter: registry.Chapter | None = None) -> list[str]:
    pack = tmp_path / "P"
    shutil.copytree(FIXTURE, pack)
    md = pack / "P1" / "chapter.md"
    text = md.read_text(encoding="utf-8")
    if edit:
        assert edit[0] in text, edit[0]
        text = text.replace(*edit)
    md.write_text(text, encoding="utf-8")
    ch = chapter or REG.chapter("P1")
    ctx = Context(repo_root=REPO, registry=REG)
    return [str(p) for p in validate_chapter(parse_chapter(text), "P1", pack / "P1", ctx, ch)]


def _needs(found: list[str]) -> list[str]:
    """What has to be done; advice is for the author to weigh."""
    return [f for f in found if "advice:" not in f]


def test_complete_fixture_meets_the_standard(tmp_path: Path) -> None:
    assert _needs(_run(tmp_path)) == []


def test_what_depends_on_the_topic_is_advice(tmp_path: Path) -> None:
    """Every line had to be explained once, and a topic without a second solution had to invent one (ADR 0032)."""
    found = [
        f for f in _run(tmp_path, (":::alternatives id=alt1", ":::practice id=pr2 kind=sysadmin")) if "advice:" in f
    ]
    assert all(f.startswith("warning:") for f in found)
    for topic in ("alternatives", "modify", "follows=", "second solution", "kind=choose"):
        assert any(topic in f for f in found), topic


@pytest.mark.parametrize(
    ("edit", "expected"),
    [
        (
            (
                '  - {id: o2, text: "Megmagyarázod, miért nem csordul túl egy nagy egész szám.", competency: python}\n',
                "",
            ),
            "[theory]: front matter needs at least 2 objectives",
        ),
        (
            ("competency: python}\nterms", "competency: docker}\nterms"),
            "[theory]: objective o2: competency must be one of python",
        ),
        ((":::summary\n", ":::exam id=v9\n"), "[theory]: no :::summary"),
        (
            ("terms: [változó, típus]", "terms: [változó, típus, kulcs]"),
            "[glossary]: term 'kulcs' is not in the pack glossary",
        ),
        (("[[típus|típusa]]", "típusa"), "[glossary]: term 'típus' is listed but never linked"),
        (('alt="A név egy nyíllal mutat az értékre"', ""), "[figures]: figure f1: alt text is required"),
        (("src=nev-ertek.svg", "src=nincs.svg"), "[figures]: figure f1: src file not found: nincs.svg"),
        (
            ("python id=ex3 level=2", "python id=ex3 level=1"),
            "[code_examples]: examples need at least 2 difficulty levels",
        ),
        (("python id=ex2 level=1", "python id=ex2 level=3"), "[code_examples]: example levels must not decrease"),
        (
            ("- L2: kiírja a kétszeresét.\n", ""),
            "[line_explanations]: example ex1: line 2 is the first use of aritmetikai műveletek, without explanation",
        ),
        (
            (":::explain for=ex3\n- L1-2: két név ugyanarra az értékre mutat.", ":::explain for=ex2\n- L1: igen, az."),
            "[line_explanations]: example ex3: no :::explain says what to notice in it",
        ),
        (("kind=debug", "kind=program"), "[exercises]: no debug exercise"),
        ((":::hint for=gy1 level", ":::hint for=gy9 level"), "[exercises]: exercise gy1: no :::hint"),
        (("kind=sysadmin", "kind=hobby"), "[practice_examples]: practice pr1: kind must be sysadmin or enterprise"),
        (("| `float` | gyors | kerekít |\n", ""), ""),  # still a table: no finding expected for alternatives
        ((":::misconception id=m2", ":::check id=k9"), "[misconceptions]: fewer than 2 :::misconception"),
        ((":::check id=k5", ":::exam id=v2"), "[quiz_exam]: 4 :::check; at least 5 are required"),
        (
            ("`<class 'int'>`.\n\nAz 5 egész szám, ezért a típusa `int`.", "`<class 'int'>`."),
            "[solutions]: check k1: the solution needs an explanation",
        ),
        (
            (":::project id=pj1 thread=monitor", ':::project id=pj1 builds_on="P14a" thread=monitor'),
            "[projects]: project builds on P14a, which comes later in the learning path",
        ),
        # standard 2 (ADR 0012)
        (
            ("x = 5\nprint(x * 2)", "for x in [5]:\n    print(x * 2)"),
            "[prerequisites]: for ciklus (for) is used in ex1",
        ),
        (("x = 5\nprint(x * 2)", "x = 5\nprint(x * 2)"), ""),
        (
            ("**Hogyan működik?** Az értékadás", "Az értékadás"),
            "[theory]: concept fo-valtozo: missing the part **Hogyan működik?**",
        ),
        (
            ("**Miről ismered fel?** Ugyanaz", "Ugyanaz"),
            "[theory]: concept fo-valtozo: missing the part **Miről ismered fel?**",
        ),
        (('covers="assign augassign"', 'covers="assign"'), "[theory]: rövidített értékadás (+=) (augassign) is new"),
        (("kind=program ladder=transfer", "kind=program ladder=guided"), "[ladder]: no transfer exercise"),
        (("ladder=guided", "ladder=hard"), "[ladder]: exercise gy1: ladder must be one of"),
        (("1. Írd le a hatványt.\n2. Tedd a `print()` zárójelébe.", ""), "[ladder]: exercise gy1: a guided exercise"),
        (("kind=debug ladder=independent", "kind=debug ladder=transfer"), "[ladder]: no independent exercise"),
        (("**Terv** Osztás", "Osztás"), "[ladder]: worked mo1: missing the part **Terv**"),
        ((" thread=monitor", ""), "[projects]: the chapter is part of the monitor program"),
        ((" check=v1", ""), "[quiz_exam]: exam v1: needs check="),
        ((" check=pj1", ""), "[projects]: project pj1: check=<file> is required"),
        ((":::solution for=pj1", ":::solution for=pj9"), "[projects]: project pj1: needs :::hint and :::solution"),
        (
            (":::project id=pj1 thread=monitor", ":::project id=pj1 thread=monitor"),
            "",
        ),  # a thread's first project needs no builds_on
        (("Egységátváltó", "Kérdezd meg a Claude-ot, és egységátváltó"), "[self_study]: line"),
    ],
)
def test_missing_elements_are_reported(tmp_path: Path, edit: tuple[str, str], expected: str) -> None:
    found = _run(tmp_path, edit)
    if expected == "":
        assert not any("[alternatives]" in f for f in found)
    else:
        assert any(expected in f for f in found), found
        assert all(f.startswith("error:") for f in found if "standard [" in f)


def test_draft_reports_warnings_not_errors(tmp_path: Path) -> None:
    found = _run(tmp_path, ("status: complete", "status: draft\nexempt: {figures: ''}"))
    assert any(f.startswith("warning:") and "exempt: a reason is required" in f for f in found)
    assert not any(f.startswith("error:") for f in found)


def test_exemption_with_reason_is_reported(tmp_path: Path) -> None:
    found = _run(tmp_path, ("terms:", "exempt: {figures: 'Csak szöveg.'}\nterms:"))
    assert "warning: P1: standard: figures exempt: Csak szöveg." in found


def test_prerequisite_recap_is_required(tmp_path: Path) -> None:
    with_pre = dataclasses.replace(REG.chapter("P1"), prerequisites=("P2",))
    found = _run(tmp_path, chapter=with_pre)
    assert "error: P1: standard [prerequisites]: no :::prereq chapter=P2 recap" in found


def test_case_study_chapter_needs_code_ref(tmp_path: Path) -> None:
    as_case = dataclasses.replace(REG.chapter("P1"), cases=("T5",))
    found = _run(tmp_path, chapter=as_case)
    assert any("[case_analysis]: registry lists cases (T5)" in f for f in found)


def test_bad_excerpt_hash_is_reported(tmp_path: Path) -> None:
    claims = FIXTURE / "P1" / "claims.yaml"
    pack = tmp_path / "x"
    shutil.copytree(FIXTURE, pack / "P")
    (pack / "P" / "P1" / "claims.yaml").write_text(
        claims.read_text(encoding="utf-8").replace("memory only.", "memory."), encoding="utf-8"
    )
    text = (pack / "P" / "P1" / "chapter.md").read_text(encoding="utf-8")
    ctx = Context(repo_root=REPO, registry=REG)
    found = [str(p) for p in validate_chapter(parse_chapter(text), "P1", pack / "P" / "P1", ctx, REG.chapter("P1"))]
    assert "error: P1: standard [source_verification]: claim c-int: excerpt_sha256 does not match the excerpt" in found


def test_unknown_standard_version(tmp_path: Path) -> None:
    assert any("unknown chapter standard 3" in f for f in _run(tmp_path, ("standard: 2", "standard: 3")))


def test_standard_1_is_superseded(tmp_path: Path) -> None:
    found = _run(tmp_path, ("standard: 2", "standard: 1"))
    assert "warning: P1:1: chapter standard 1 is superseded by standard 2 (ADR 0012)" in found
    assert not any("[ladder]" in f for f in found)


def test_thread_program_file_is_required(tmp_path: Path) -> None:
    pack = tmp_path / "P"
    shutil.copytree(FIXTURE, pack)
    (pack / "P1" / "projects" / "monitor.py").unlink()
    text = (pack / "P1" / "chapter.md").read_text(encoding="utf-8")
    ctx = Context(repo_root=REPO, registry=REG)
    found = [str(p) for p in validate_chapter(parse_chapter(text), "P1", pack / "P1", ctx, REG.chapter("P1"))]
    assert any("projects/monitor.py is missing" in f for f in found)


def test_the_last_program_of_a_stage_is_an_independent_one(tmp_path: Path) -> None:
    missing = "[projects]: the chapter closes the stage first-steps: needs an independent program"
    closing = dataclasses.replace(REG.chapter("P1"), id="P4")
    assert any(missing in f for f in _run(tmp_path / "a", chapter=closing))

    own = """:::project id=pj2 builds_on="P1" check=pj2
Önálló program.
:::

"""
    found = _run(tmp_path / "b", (":::summary\n", own + ":::summary\n"), closing)
    assert not any(missing in f for f in found)
    assert any("[projects]: project pj2: needs :::hint and :::solution" in f for f in found)


def test_a_program_of_files_cannot_be_complete_without_its_checks(tmp_path: Path) -> None:
    threads = [dataclasses.replace(t, form="files") for t in REG.threads]
    reg = dataclasses.replace(REG, threads=threads)
    text = (FIXTURE / "P1" / "chapter.md").read_text(encoding="utf-8")
    ctx = Context(repo_root=REPO, registry=reg)
    found = [str(p) for p in validate_chapter(parse_chapter(text), "P1", FIXTURE / "P1", ctx, reg.chapter("P1"))]
    assert any("the monitor program is a folder of files; its checks are not built yet" in f for f in found)


def test_construct_taught_by_a_non_prerequisite_is_named(tmp_path: Path) -> None:
    found = _run(tmp_path, ("x = 5\nprint(x * 2)", "x = 5\nprint(type(x))"))
    assert any("type() (bi:type) is used in ex1 but not taught yet: it is taught later, in P2" in f for f in found)


def test_template_lists_every_standard_directive() -> None:
    from stacklab.core.parse import DIRECTIVES

    template = (REPO / "content" / "templates" / "chapter.md").read_text(encoding="utf-8")
    used = {d for d in DIRECTIVES if f":::{d} " in template or f":::{d}\n" in template}
    assert DIRECTIVES - used <= {"prediction", "trace", "viz", "walkthrough", "scenario", "code-ref"}


def test_readme_shows_the_real_registry_output() -> None:
    line = f"registry: OK - {len(REG.chapters)} chapters in {len(REG.stages)} stages, {len(REG.dimensions)} dimensions"
    for name in ("README.md", "docs/parancsok.md"):
        assert line in (REPO / name).read_text(encoding="utf-8"), name


def test_readme_counts_the_examples_and_tasks_of_every_finished_chapter() -> None:
    """A chapter that is deepened later changes its row, and nobody remembers the table."""
    rows = re.findall(
        r"^\| (\d+) \| (.+?) \| (\d+) \| (\d+) \|$", (REPO / "README.md").read_text(encoding="utf-8"), re.M
    )
    real = []
    for number, ident in enumerate(REG.path, 1):
        chapter = REG.chapter(ident)
        source = REPO / "content" / "packs" / chapter.pack / ident / "chapter.md"
        if source.is_file():
            text = source.read_text(encoding="utf-8")
            examples = re.findall(r"^```(?:python|terminal) id=", text, re.M)
            tasks = re.findall(r"^:::(?:exercise|exam|project) ", text, re.M)
            real.append((str(number), chapter.hu.split(":")[0], str(len(examples)), str(len(tasks))))
    assert [(number, title.split(":")[0], *counts) for number, title, *counts in rows] == real


def test_docs_show_the_current_qa_hash_of_p4() -> None:
    """The documented `stacklab qa run P4` output must belong to the current chapter."""
    current = registry.content_hash(REPO / "content" / "packs" / "P" / "P4")[:12]
    for name in ("README.md", "docs/parancsok.md"):
        assert f"qa P4: content_hash {current}" in (REPO / name).read_text(encoding="utf-8"), name


@pytest.mark.parametrize(
    ("edit", "expected"),
    [
        ((":::check id=k2 objective=o2", ":::check id=k2"), "[quiz_exam]: check k2: objective= is required"),
        (
            (":::exercise id=gy1 objective=o2", ":::exercise id=gy1 objective=o9"),
            "[exercises]: exercise gy1: unknown objective 'o9'",
        ),
        (
            ("objective=o2", "objective=o1"),
            "[quiz_exam]: objective o2 is not measured",
        ),
    ],
)
def test_measured_items_name_the_objectives_they_measure(tmp_path: Path, edit: tuple[str, str], expected: str) -> None:
    """ADR 0011: mastery is estimated per objective, so every item says which objectives it measures."""
    problems = _run(tmp_path, edit)
    assert any(expected in p for p in problems), problems


def test_hints_are_graded(tmp_path: Path) -> None:
    """M02: an exercise's hints go from a direction to a concrete step, so one hint is not a ladder."""
    problems = _run(tmp_path / "a", (":::hint for=gy1 level=2\nA második, konkrétabb lépés.\n:::\n", ""))
    assert any("exercise gy1: 1 hint level(s); at least 2 are required" in p for p in problems), problems
    problems = _run(tmp_path / "b", (":::hint for=gy1 level=2", ":::hint for=gy1 level=3"))
    assert any("exercise gy1: hint levels must be 1, 2" in p for p in problems), problems


def _tries_of(*items: str) -> list[str]:
    """What the rule on tries says about these concepts (c1, c2, …) and tasks (try, guided)."""
    blocks = [
        f":::concept id={x}\nSzöveg.\n:::" if x.startswith("c") else f":::exercise id=e ladder={x}\nFeladat.\n:::"
        for x in items
    ]
    rep = standard.StandardReport()
    standard._tries(rep, parse_chapter("\n\n".join(blocks)).body.walk())
    return [m for messages in rep.missing.values() for m in messages]


def test_explanations_do_not_pile_up_without_a_try() -> None:
    """Ten to sixteen examples came before the first checked line of the first two chapters (ADR 0022)."""
    assert _tries_of("c1", "c2", "c3", "try", "c4", "c5", "c6", "guided") == []
    assert _tries_of("c1", "c2", "c3", "c4", "c5", "try") == [
        "4 concepts in a row with nothing to do in between: c1, c2, c3, c4"
    ]


def test_a_prediction_or_a_value_to_change_is_something_to_do() -> None:
    concepts = "\n\n".join(f":::concept id=c{k}\nSzöveg.\n:::" for k in (1, 2))
    between = (":::prediction id=j1\nMit ír ki?\n:::", '```python id=ex1 vary="x:1:9"\nx = 1\nprint(x)\n```')
    for block in between:
        rep = standard.StandardReport()
        standard._tries(rep, parse_chapter(f"{concepts}\n\n{block}\n\n{concepts}").body.walk(), 2)
        assert rep.unmet() == {}


def test_a_try_does_not_replace_a_rung_and_needs_one_hint(tmp_path: Path) -> None:
    task = ":::exercise id=pb1 objective=o1 kind=program ladder=try\nÍrd át.\n:::\n\n"
    solution = ":::solution for=pb1\nÍgy.\n\nEzért.\n:::\n\n"
    hint = ":::hint for=pb1 level=1\nNézd meg újra.\n:::\n\n"
    before = ":::worked"
    assert _needs(_run(tmp_path / "a", (before, task + hint + solution + before))) == []
    assert any("exercise pb1: no :::hint" in f for f in _run(tmp_path / "b", (before, task + solution + before)))


def test_only_a_task_with_a_program_needs_an_example_first(tmp_path: Path) -> None:
    rest = ":::hint for=pb1 level=1\nNézd meg újra.\n:::\n\n:::solution for=pb1\nÍgy.\n\nEzért.\n:::\n\n"
    before = "```python id=ex1 "
    for kind, too_early in (("predict", False), ("design", False), ("program", True)):
        task = f":::exercise id=pb1 objective=o1 kind={kind} ladder=try\nHol van most?\n:::\n\n{rest}"
        needs = _needs(_run(tmp_path / kind, (before, task + before)))
        assert any("before any example" in n for n in needs) is too_early, kind


def test_an_explanation_is_a_whole_sentence(tmp_path: Path) -> None:
    """C064: sentences were cut into pieces so that every line has an explanation of its own."""
    cut = ("- L2: kiírja a kétszeresét.", "- L2: kiírja a")
    assert any("L2: is not a whole sentence" in p for p in _run(tmp_path, cut))


def test_an_explanation_does_more_than_name_the_line(tmp_path: Path) -> None:
    named = ("- L2: kiírja a kétszeresét.", "- L2: a kiírás.")
    assert any("only names the line" in p for p in _run(tmp_path, named))


def test_an_objective_about_a_way_of_working_needs_work_of_its_own(tmp_path: Path) -> None:
    """C065: a Git objective could be mastered without a single commit."""
    marked = ('szám.", competency: python}', 'szám.", competency: python, own_work: true}')
    assert any("objective o2: own_work needs a place=folder task" in p for p in _run(tmp_path, marked))


def _thinking_of(text: str) -> list[str]:
    rep = standard.StandardReport()
    nodes = parse_chapter(text).body.walk()
    standard._thinking(rep, nodes)
    standard._exercises_and_solutions(rep, nodes)
    return [*rep.advice, *(m for messages in rep.missing.values() for m in messages)]


GROWN = """
:::concept id=c1 covers="if"
**Miről ismered fel?** A feladat egy határról szól.
:::

:::exercise id=pb1 kind=modify check=a
Írd át.
:::

:::exercise id=gy1 kind=program check=b follows=pb1
Megváltozott a követelmény.
:::

```python solves=gy1 alt="Ciklus nélkül"
print(1)
```

:::check id=k1 kind=choose
Melyik?
:::

:::check id=k2 kind=choose
Melyik?
:::
"""


@pytest.mark.parametrize(
    ("edit", "expected"),
    [
        (("**Miről ismered fel?**", "**Mikor?**"), "concept c1: missing the part **Miről ismered fel?**"),
        (("kind=modify", "kind=program"), "no modify exercise"),
        ((" follows=pb1", ""), "no exercise with follows=<id>"),
        (("follows=pb1", "follows=gy9"), "exercise gy1: follows=gy9 is not an earlier checked exercise"),
        ((' alt="Ciklus nélkül"', ""), "no second solution to compare"),
        ((":::check id=k2 kind=choose", ":::check id=k2"), "1 :::check kind=choose"),
    ],
)
def test_a_reworked_chapter_leads_from_following_to_planning(edit: tuple[str, str], expected: str) -> None:
    """ADR 0031: recognise the tool, change a program, compare solutions, meet a changed requirement."""
    assert not any(expected in p for p in _thinking_of(GROWN))
    assert edit[0] in GROWN
    problems = _thinking_of(GROWN.replace(*edit, 1))
    assert any(expected in p for p in problems), problems
