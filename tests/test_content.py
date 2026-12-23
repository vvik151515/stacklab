"""Content format: parser, AST, validator, code references, loader."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from stacklab import registry
from stacklab.core import coderef, loader
from stacklab.core.names import names
from stacklab.core.parse import parse_attrs, parse_chapter
from stacklab.core.validate import Context, validate_chapter

REPO = Path(__file__).resolve().parents[1]

GOOD = """---
id: P1
title: Értékek, típusok, operátorok
title_en: Values, types, operators
---
# Értékek

A [[változó|változók]] neve egy értékre mutat.

:::claim id=c-int
Az `int` tetszőleges pontosságú.
:::

:::exercise id=gy1
Írj programot.
:::

```python
x = 2 ** 100
print(x)
```

```python runnable=false
for i in ...
```
"""


def _chapter(tmp_path: Path, text: str, claims: str | None = "claims:\n  - id: c-int\n") -> Path:
    pack = tmp_path / "P"
    d = pack / "P1"
    d.mkdir(parents=True, exist_ok=True)
    (d / "chapter.md").write_text(text, encoding="utf-8")
    if claims is not None:
        (d / "claims.yaml").write_text(claims, encoding="utf-8")
    (pack / "glossary.yaml").write_text("terms:\n  változó: {hu: változó, en: variable}\n", encoding="utf-8")
    return d


def _problems(tmp_path: Path, text: str, **kw: object) -> list[str]:
    d = _chapter(tmp_path, text, **kw)  # type: ignore[arg-type]
    parsed = parse_chapter((d / "chapter.md").read_text(encoding="utf-8"))
    return [str(p) for p in validate_chapter(parsed, "P1", d, Context(repo_root=REPO))]


# --- parser ---------------------------------------------------------------


def test_ast_shape() -> None:
    parsed = parse_chapter(GOOD)
    assert parsed.meta["id"] == "P1"
    types = [n.type for n in parsed.body.walk()]
    assert {"heading", "paragraph", "term", "directive", "code", "inline_code"} <= set(types)
    term = next(n for n in parsed.body.walk() if n.type == "term")
    assert term.attrs == {"term": "változó"} and term.text == "változók"
    claim = next(n for n in parsed.body.walk() if n.type == "directive")
    assert claim.attrs["name"] == "claim" and claim.attrs["params"] == {"id": "c-int"}
    assert claim.line == 10
    out = parsed.to_dict()
    assert out["body"]["type"] == "document"


def test_parse_attrs_quotes_and_errors() -> None:
    assert parse_attrs('viz id=v1 title="Két szó"') == ("viz", {"id": "v1", "title": "Két szó"}, None)
    assert parse_attrs("viz id")[2] == "attribute 'id' is not key=value"
    assert parse_attrs('viz title="open')[2] is not None


def test_crlf_input_is_normalised() -> None:
    assert parse_chapter(GOOD.replace("\n", "\r\n")).to_dict() == parse_chapter(GOOD).to_dict()


# --- validator --------------------------------------------------------------


def test_good_chapter_is_clean(tmp_path: Path) -> None:
    assert _problems(tmp_path, GOOD) == []


@pytest.mark.parametrize(
    ("change", "expected"),
    [
        (("title_en: Values, types, operators\n", ""), "front matter needs a non-empty 'title_en'"),
        (("id: P1\n", "id: P2\n"), "front matter id 'P2' does not match folder 'P1'"),
        ((":::exercise id=gy1", ":::exercise"), ":::exercise needs id="),
        ((":::exercise id=gy1", ":::exercise id=c-int"), "duplicate id 'c-int'"),
        ((":::exercise id=gy1", ":::quiz id=q1"), "unknown directive :::quiz"),
        (("[[változó|változók]]", "[[típus]]"), "unknown glossary term [[típus]]"),
        (("x = 2 ** 100", "x = = 2"), "python example does not compile"),
        (("Írj programot.", "TODO: feladat"), "placeholder text: 'TODO'"),
        (("Írj programot.", "<b>kiemelt</b>"), "raw HTML is not allowed"),
        (("Írj programot.", "![ábra](kep.png)"), "image target not found: kep.png"),
        ((":::claim id=c-int", ":::claim id=c-other"), "claim 'c-other' is not in claims.yaml"),
        (
            (":::claim id=c-int", "## Vizsga\n\nEgy.\n\n## Vizsga\n\n:::claim id=c-int"),
            "a second section is called 'Vizsga'",
        ),
        ((":::claim id=c-int", "## Vizsga\n\n## Példa\n\n:::claim id=c-int"), "section 'Vizsga' is empty"),
    ],
)
def test_validator_rejects(tmp_path: Path, change: tuple[str, str], expected: str) -> None:
    text = GOOD.replace(*change)
    assert text != GOOD
    assert any(expected in p for p in _problems(tmp_path, text)), _problems(tmp_path / "again", text)


NAMED = GOOD.replace("```python\nx = 2 ** 100", "```python id=ex1\nx = 2 ** 100")


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Nézd meg az [1. példát](example:ex1), aztán az [1. feladatot](task:gy1).", None),
        ("Nézd meg az [2. példát](example:ex1).", "ex1 is the '1. példa' of this chapter"),
        ("Nézd meg az [1. példát](example:ex9).", "link to ex9: no such example or task"),
        ("Nézd meg az `ex1` példát.", "ex1 is an internal id: write [1. példa](example:ex1)"),
    ],
)
def test_an_example_is_named_as_the_reader_sees_it(tmp_path: Path, text: str, expected: str | None) -> None:
    """The page used to show the ids, and one of them, k-valaszt-in, gave the answer away (C066)."""
    found = [p for p in _problems(tmp_path, NAMED + f"\n{text}\n") if "ex1" in p or "ex9" in p or "gy1" in p]
    assert (found == []) if expected is None else (len(found) == 1 and expected in found[0])


def test_every_item_is_numbered_by_its_kind() -> None:
    text = (
        "```python id=a\nx = 1\n```\n\n:::check id=k kind=single objective=o1\n- [x] igen\n- [ ] nem\n:::\n\n"
        ":::exercise id=t ladder=try\n:::\n\n:::exercise id=g ladder=guided\n:::\n\n"
        "```python id=b\nx = 2\n```\n\n:::exam id=v\n:::\n"
    )
    assert names(parse_chapter(f"---\nid: P1\n---\n{text}").body.walk()) == {
        "a": "1. példa", "k": "1. kérdés", "t": "1. próba", "g": "1. feladat", "b": "2. példa", "v": "vizsgafeladat",
    }  # fmt: skip


def test_expect_error_example_need_not_compile(tmp_path: Path) -> None:
    text = GOOD.replace("```python\nx = 2 ** 100", "```python expect=error\nx = = 2")
    assert text != GOOD
    assert not any("does not compile" in p for p in _problems(tmp_path, text))


def test_unclosed_directive(tmp_path: Path) -> None:
    text = GOOD.replace("Írj programot.\n:::\n", "Írj programot.\n")
    assert any(":::exercise is not closed" in p for p in _problems(tmp_path, text))


def test_claim_without_claims_file(tmp_path: Path) -> None:
    probs = _problems(tmp_path, GOOD, claims=None)
    assert any("no claims.yaml" in p for p in probs)


def test_unused_claim_is_a_warning(tmp_path: Path) -> None:
    probs = _problems(tmp_path, GOOD, claims="claims:\n  - id: c-int\n  - id: c-spare\n")
    assert probs == ["warning: P1: claims.yaml entry 'c-spare' is not used in the chapter"]


def test_case_reference(tmp_path: Path) -> None:
    casebook = tmp_path / "cases"
    casebook.mkdir()
    (casebook / "C009-rewrite.md").write_text("x\n", encoding="utf-8")
    d = _chapter(tmp_path, GOOD + "\n:::case id=C009\n:::\n\n:::case id=C010\n:::\n\n:::case id=9\n:::\n")
    parsed = parse_chapter((d / "chapter.md").read_text(encoding="utf-8"))
    probs = [str(p) for p in validate_chapter(parsed, "P1", d, Context(REPO, casebook))]
    assert any("case C010 not found" in p for p in probs)
    assert any("case id '9' must look like C001" in p for p in probs)
    assert not any("C009" in p for p in probs)


# --- code references ----------------------------------------------------------


def test_code_ref_pinned_fresh_and_stale(tmp_path: Path) -> None:
    src = tmp_path / "mod.py"
    src.write_text(
        "import x\n\n\n@dec\ndef f():\n    return 1\n\n\nclass Box:\n    def m(self):\n        pass\n", encoding="utf-8"
    )
    snip = coderef.resolve(tmp_path, "mod.py", symbol="f")
    assert (snip.start, snip.end) == (4, 6)  # decorator included
    assert coderef.resolve(tmp_path, "mod.py", symbol="Box.m").start == 10
    assert coderef.resolve(tmp_path, "mod.py", lines="1-1").text == "import x\n"

    def check(pin: str) -> list[str]:
        text = GOOD + f"\n:::code-ref path=mod.py symbol=f sha256={pin}\n:::\n"
        d = _chapter(tmp_path / pin[:8], text)
        parsed = parse_chapter((d / "chapter.md").read_text(encoding="utf-8"))
        return [str(p) for p in validate_chapter(parsed, "P1", d, Context(tmp_path))]

    assert check(snip.sha256) == []
    src.write_text(src.read_text(encoding="utf-8").replace("return 1", "return 2"), encoding="utf-8")
    assert any("stale code-ref mod.py" in p for p in check(snip.sha256))
    assert any("needs sha256=" in p for p in check("deadbeef"))


@pytest.mark.parametrize(
    ("kwargs", "message"),
    [
        ({"path": "missing.py", "symbol": "f"}, "file not found"),
        ({"path": "../x.py", "symbol": "f"}, "repository-relative"),
        ({"path": "mod.py"}, "exactly one of"),
        ({"path": "mod.py", "symbol": "nope"}, "not found"),
        ({"path": "mod.py", "lines": "3-1"}, "outside"),
        ({"path": "mod.py", "lines": "a-b"}, "must look like"),
        ({"path": "notes.txt", "symbol": "f"}, "Python files only"),
    ],
)
def test_code_ref_errors(tmp_path: Path, kwargs: dict[str, str], message: str) -> None:
    (tmp_path / "mod.py").write_text("def f():\n    return 1\n", encoding="utf-8")
    (tmp_path / "notes.txt").write_text("hi\n", encoding="utf-8")
    with pytest.raises(coderef.CodeRefError, match=message):
        coderef.resolve(tmp_path, **kwargs)


def test_code_ref_on_this_repository() -> None:
    snip = coderef.resolve(REPO, "engine/stacklab/registry.py", symbol="_find_cycle")
    assert snip.text.startswith("def _find_cycle(")


# --- loader -------------------------------------------------------------------


def test_loader_finds_registered_and_stray_folders(tmp_path: Path) -> None:
    reg = registry.load(REPO / "content")
    (tmp_path / "P" / "P1").mkdir(parents=True)
    (tmp_path / "P" / "P99").mkdir()
    (tmp_path / "P" / "assets").mkdir()
    roots = {"P": tmp_path / "P"}
    assert [s.chapter.id for s in loader.find_chapters(reg, roots)] == ["P1"]
    assert [d.name for d in loader.unregistered_folders(reg, roots)] == ["P99"]


def test_p4_totals_check_names_the_cause_of_each_known_wrong_solution() -> None:
    """A failure message must point at the real bug, not at a generic one (C031)."""
    from stacklab.lab import checks

    folder = REPO / "content" / "packs" / "P" / "P4" / "checks"
    source = (folder / "gy_osszeg.py").read_text(encoding="utf-8")

    def totals(name: str) -> str:
        result = checks.run_checks(source, (folder / f"{name}.py").read_text(encoding="utf-8"))
        return next(c["message"] for c in result["checks"] if c["name"] == "check_totals")

    assert "kezdőérték" not in totals("gy_osszeg_wrong_last")
    assert "nagyobb" in totals("gy_osszeg_wrong_last")
    assert "kezdőérték" in totals("gy_osszeg_wrong_reset")


# --- references to other chapters -------------------------------------------


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("A [21. fejezet](chapter:P9) tanítja.", None),
        ("A [21. fejezetben](chapter:P9) jön.", None),
        ("A [9. fejezet](chapter:P9) tanítja.", "P9 is chapter 21 of the learning path, not 9"),
        ("A 13. fejezet tanítja.", "must be a link that names the chapter"),
        ("A **13. fejezetben** jön.", "must be a link that names the chapter"),
        ("A [13. fejezet](chapter:P99) tanítja.", "no such chapter in the learning path"),
        ("A [kivételek](chapter:P9) később jönnek.", "the text must name the chapter, such as '21. fejezet'"),
    ],
)
def test_chapter_references_follow_the_learning_path(tmp_path: Path, text: str, expected: str | None) -> None:
    d = _chapter(tmp_path, GOOD + "\n" + text + "\n")
    parsed = parse_chapter((d / "chapter.md").read_text(encoding="utf-8"))
    ctx = Context(repo_root=REPO, registry=registry.load(REPO / "content"))
    found = [str(p) for p in validate_chapter(parsed, "P1", d, ctx) if "chapter" in p.message and "fejezet" in str(p)]
    found += [str(p) for p in validate_chapter(parsed, "P1", d, ctx) if "learning path" in p.message]
    assert (expected is None and not found) or any(expected and expected in f for f in found), found


def test_the_written_chapters_name_other_chapters_by_their_number() -> None:
    """P2-P4 used to say "9. fejezet" for P9, which was the 13th chapter of the learning path then."""
    ctx = Context(repo_root=REPO, registry=registry.load(REPO / "content"))
    for md in sorted((REPO / "content" / "packs").glob("*/*/chapter.md")):
        cid = md.parent.name
        parsed = parse_chapter(md.read_text(encoding="utf-8"))
        wrong = [str(p) for p in validate_chapter(parsed, cid, md.parent, ctx) if p.severity == "error"]
        assert not wrong


def test_the_growing_programs_name_the_chapter_they_continue_in() -> None:
    """The comment on top of the P7 monitor promised files for the 12th chapter; the path had moved them to the 20th."""
    reg = registry.load(REPO / "content")
    for file in sorted((REPO / "content" / "packs").glob("*/*/projects/*.py")):
        thread = next(t for t in reg.threads if t.id == file.stem)
        after = thread.chapters[thread.chapters.index(file.parent.parent.name) + 1 :]
        named = re.findall(r"(\d+)\. fejezet", file.read_text(encoding="utf-8"))
        assert set(named) <= {str(reg.number(c)) for c in after}, f"{file.parent.parent.name}: {named}"
