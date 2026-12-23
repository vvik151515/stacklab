"""Earlier knowledge comes back in later tasks (ADR 0038)."""

from __future__ import annotations

from pathlib import Path

import pytest

from stacklab import registry
from stacklab.config import load_config
from stacklab.core import returning, syllabus
from stacklab.core.parse import parse_chapter
from stacklab.server.content import Library

ROOT = Path(__file__).resolve().parents[1]
REG = registry.load(ROOT / "content")
PACKS = {p: ROOT / "content" / "packs" / p for p in REG.packs}


def _task(recalls: str, text: str = "Mi hiányzik?", hint: str = "Lásd a [7. fejezetet](chapter:P7).") -> str:
    head = f':::exercise id=gy objective=o1 kind=program ladder=independent recalls="{recalls}"\n{text}\n:::\n\n'
    return head + f":::hint for=gy level=1\n{hint}\n:::\n"


@pytest.mark.parametrize(
    ("chapter", "expected"),
    [
        (_task("P7.o5"), None),
        (_task("P7.o99"), "has no such objective"),
        (_task("P11.o1"), "is not an objective of an earlier chapter"),
        (_task("P7.o5", text="Halmazzal, mint a [7. fejezetben](chapter:P7)."), "nothing is left to recall"),
        (_task("P7.o5", hint="Gondolkodj."), "no hint links to P7"),
    ],
)
def test_the_task_does_not_say_what_to_recall_but_a_hint_does(chapter: str, expected: str | None) -> None:
    found = [m for _, m in returning.problems(parse_chapter(chapter).body.walk(), "P10", REG, PACKS)]
    assert (found == []) if expected is None else (len(found) == 1 and expected in found[0])


def test_the_page_gets_the_chapter_and_the_objective() -> None:
    (row,) = returning.shown(parse_chapter(_task("P7.o5")).body.walk(), REG, PACKS)["gy"]
    assert (row["chapter"], row["number"]) == ("P7", 7) and row["objective"].startswith("Halmazzal")
    library = Library.load(ROOT, load_config(ROOT))
    first, later = library.chapter("P1"), library.chapter("P7")
    assert first is not None and first["recalls"] == {}  # there is nothing before the first chapter
    assert later is not None and [r["number"] for r in later["recalls"]["gy-egyforma"]] == [6]


def test_what_no_later_task_uses_comes_first(tmp_path: Path) -> None:
    syl = syllabus.Syllabus({"P1": ("bi:print", "bi:round"), "P2": ("fstring",), "P3": ("if",)})
    programs = {"P1": "print(round(1.5))", "P2": "print(f'{1}')", "P3": "if 1:\n    print(2)"}
    folders = {}
    for cid, program in programs.items():
        folders[cid] = tmp_path / cid
        folders[cid].mkdir()
        (folders[cid] / "chapter.md").write_text(f"```python solves=gy\n{program}\n```\n", encoding="utf-8")
    assert returning.returns(syl, folders) == [
        ("bi:round", "P1", []),
        ("fstring", "P2", []),
        ("bi:print", "P1", ["P2", "P3"]),
    ]
