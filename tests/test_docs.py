"""The documentation stays true: its links lead somewhere, its indexes are complete, its numbers and quotes are real."""

from __future__ import annotations

import re
import struct
from pathlib import Path

import pytest

from stacklab import registry
from stacklab.qa import curriculum

REPO = Path(__file__).resolve().parents[1]
DOCS = REPO / "docs"
REG = registry.load(REPO / "content")
PAGES = sorted(p for p in [*REPO.glob("*.md"), REPO / "content" / "README.md", *DOCS.rglob("*.md")])
# Hungarian first; a page for readers from outside has an English twin called ``x.en.md`` (ADR 0041).
PAIRS = [(p.with_name(p.name.replace(".en.md", ".md")), p) for p in PAGES if p.name.endswith(".en.md")]
TOURS = [DOCS / "engineering" / "code-tour.md", DOCS / "engineering" / "code-tour.en.md"]
READMES = [REPO / "README.md", REPO / "README.en.md"]

LINK = re.compile(r"\]\(([^)\s]+)\)|(?:href|src|srcset)=\"([^\"]+)\"")
FENCE = re.compile(r"^```.*?^```$", re.M | re.S)


def text_of(page: Path) -> str:
    return page.read_text(encoding="utf-8")


def links(page: Path) -> list[str]:
    """What a page links to inside the repository; code blocks hold examples, not links."""
    found = [a or b for a, b in LINK.findall(FENCE.sub("", text_of(page)))]
    return [x for x in found if not re.match(r"[a-z]+:", x)]


def anchors(page: Path) -> set[str]:
    """The names GitHub gives to the headings of a page."""
    seen: dict[str, int] = {}
    names = set()
    for title in re.findall(r"^#{1,6} (.+)$", FENCE.sub("", text_of(page)), re.M):
        plain = re.sub(r"\[([^]]*)\]\([^)]*\)", r"\1", title).replace("`", "")
        name = re.sub(r"[^\w\- ]", "", plain.strip().lower()).replace(" ", "-")
        names.add(name if name not in seen else f"{name}-{seen[name]}")
        seen[name] = seen.get(name, 0) + 1
    return names


def name(page: Path) -> str:
    return page.relative_to(REPO).as_posix()


@pytest.mark.parametrize("page", PAGES, ids=name)
def test_every_link_leads_somewhere(page: Path) -> None:
    wrong = []
    for link in links(page):
        path, _, anchor = link.partition("#")
        target = (page.parent / path).resolve() if path else page
        if not target.exists() or (anchor and target.suffix == ".md" and anchor not in anchors(target)):
            wrong.append(link)
    assert not wrong


@pytest.mark.parametrize(
    ("index", "folder"),
    [
        ("docs/README.md", "docs/guide"),
        ("docs/README.md", "docs/authoring"),
        ("docs/README.md", "docs/engineering"),
        ("docs/README.md", "docs/project"),
        ("docs/adr/README.md", "docs/adr"),
        ("docs/cases/README.md", "docs/cases"),
    ],
)
def test_an_index_lists_every_page_of_its_folder(index: str, folder: str) -> None:
    page = REPO / index
    listed = {(page.parent / x.partition("#")[0]).resolve() for x in links(page)}
    pages = [p for p in (REPO / folder).glob("*.md") if not p.name.endswith(".en.md")]
    missing = [name(p) for p in pages if p != page and p.resolve() not in listed]
    assert not missing


def test_an_english_page_leads_to_english_pages_where_there_are_any() -> None:
    twins = {hungarian.resolve() for hungarian, _ in PAIRS}
    for hungarian, english in PAIRS:
        targets = {(english.parent / x.partition("#")[0]).resolve() for x in links(english) if x[0] != "#"}
        assert targets & twins == {hungarian.resolve()}, name(english)


def test_the_guide_to_the_course_names_every_pack() -> None:
    listed = set(re.findall(r"`([A-Z])` \|", text_of(REPO / "content" / "README.md")))
    assert listed == {c.pack for c in REG.chapters}


@pytest.mark.parametrize("tour", TOURS, ids=name)
def test_the_code_tour_points_at_things_that_exist(tour: Path) -> None:
    stops = re.findall(r"\[`([^`]+)`, `([^`]+)`\]\(([^)]+)\)", text_of(tour))
    assert len(stops) >= 12
    for file, symbol, path in stops:
        target = (tour.parent / path).resolve()
        assert target.name == file
        assert re.search(
            rf"^\s*(?:async )?(?:export )?(?:def|class|function|const)? ?{symbol}\b", text_of(target), re.M
        )


def test_the_code_shown_in_the_tour_is_in_the_program() -> None:
    engine = [text_of(p) for p in (REPO / "engine").rglob("*.py")]
    shown = [re.findall(r"^```python\n(.*?)^```$", text_of(tour), re.M | re.S) for tour in TOURS]
    assert shown[0] == shown[1]
    assert len(shown[0]) >= 4
    for block in shown[0]:
        assert any(block in source for source in engine), block


def shape(page: Path) -> list[str]:
    """Headings, tables, code, pictures and lists in order, without their words."""
    starts = {"#": "heading", "|": "row", "```": "code", "<": "html", "- ": "item"}
    lines = [x.strip() for x in text_of(page).splitlines()]
    return [x.split(" ")[0] if x[0] == "#" else starts[k] for x in lines for k in starts if x.startswith(k)]


def same_target(link: str) -> str:
    """A link without the marks of the language: ``x.en.md`` and ``x.md``, ``architecture-hu``, a heading's name."""
    return re.sub(r"\.en(?=\.md)|-hu(?=-)|(?<=#).*", "", link)


@pytest.mark.parametrize("pair", PAIRS, ids=lambda pair: name(pair[0]))
def test_both_languages_say_the_same_thing_in_the_same_order(pair: tuple[Path, Path]) -> None:
    hungarian, english = pair
    assert shape(hungarian) == shape(english)
    assert sorted(map(same_target, links(hungarian))) == sorted(map(same_target, links(english)))


def test_the_readmes_give_the_real_numbers() -> None:
    folders = [REPO / "content" / "packs" / c.pack / c.id for c in REG.chapters]
    ready = [curriculum.counted(f) for f in folders if (f / "chapter.md").is_file()]
    chapters, examples, tasks = len(ready), sum(e for e, _ in ready), sum(t for _, t in ready)
    magyar, english = (text_of(p) for p in READMES)
    assert f"The first {chapters} chapters are ready" in english
    assert f"{examples} examples that are run and {tasks} exercises that are checked" in english
    assert f"The whole path has {len(REG.path)} chapters" in english
    assert f"Az első {chapters} fejezet kész" in magyar
    assert f"{examples} lefuttatott példa és {tasks} ellenőrzött feladat" in magyar
    assert f"A teljes tanulási út {len(REG.path)} fejezet" in magyar


@pytest.mark.parametrize("page", [*READMES, DOCS / "guide" / "features.md"], ids=name)
def test_a_picture_shows_something(page: Path) -> None:
    """A screenshot taken before the page was drawn is one flat colour, and compresses to nearly nothing."""
    pictures = [(page.parent / x).resolve() for x in links(page) if x.endswith(".png")]
    assert pictures
    for picture in pictures:
        data = picture.read_bytes()
        width, height = struct.unpack(">II", data[16:24])
        assert len(data) / (width * height) > 0.01, picture.name


def test_the_commands_page_shows_real_output() -> None:
    page = text_of(DOCS / "guide" / "commands.md")
    size = f"{len(REG.chapters)} chapters in {len(REG.stages)} stages, {len(REG.dimensions)} dimensions"
    assert f"registry: OK - {size}" in page
    current = registry.content_hash(REPO / "content" / "packs" / "P" / "P4")[:12]
    assert f"qa P4: content_hash {current}" in page
