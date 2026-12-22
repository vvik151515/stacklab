"""Construct detection and the syllabus (ADR 0012)."""

from __future__ import annotations

from pathlib import Path

import pytest

from stacklab import registry
from stacklab.core import constructs, syllabus

REPO = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize(
    ("code", "expected"),
    [
        ("x = 5\nprint(x * 2)", {"assign", "int", "bi:print", "arith"}),
        ("print(7 // 2, 7 % 2, 2 ** 8)", {"bi:print", "int", "floordiv-mod", "pow"}),
        ("n = 0\nn += 1", {"assign", "int", "augassign"}),
        ('print(f"{3.14159:.2f}")', {"bi:print", "fstring", "fstring-format", "float", "str"}),
        (
            "for i in range(3):\n    if i > 1:\n        break",
            {"for", "bi:range", "int", "if", "compare", "break-continue"},
        ),
        ("a, b = 1, 2", {"assign", "unpack", "tuple", "int"}),
        ('"ERROR" in line.upper()', {"str", "in", "meth:upper"}),
        ("s = 'abc'\ns[1:]", {"assign", "str", "slice", "int"}),
        ("0 < x <= 10", {"int", "compare", "compare-chain"}),
        ("import json\njson.loads('1')", {"import", "mod:json", "str"}),
        ("from pathlib import Path\nPath('a').read_text()", {"import", "mod:pathlib", "str", "meth:read_text"}),
        ("try:\n    pass\nexcept ValueError as exc:\n    raise", {"try", "pass", "bi:ValueError", "raise"}),
        ("[x for x in y if x]", {"comprehension"}),
    ],
)
def test_used(code: str, expected: set[str]) -> None:
    assert constructs.used(code) == expected


def test_own_names_are_not_built_ins() -> None:
    code = "def len(x):\n    return 1\nprint(len([]))"
    assert "bi:len" not in constructs.used(code)
    assert {"def", "bi:print", "list", "int"} <= constructs.used(code)


def test_annotations_count_once_and_hide_their_contents() -> None:
    used = constructs.used("def f(x: int | None = None) -> dict[str, int]:\n    return {}")
    assert {"def", "annotations", "default-args", "none", "dict"} <= used
    assert "bitwise" not in used and "index" not in used and "bi:int" not in used


def test_attribute_of_an_imported_module_is_part_of_the_module() -> None:
    used = constructs.used("import math\nprint(math.pi)")
    assert "attribute" not in used and "mod:math" in used
    assert "attribute" in constructs.used("p = Path('a')\nprint(p.name)")


def test_labels_and_known_ids() -> None:
    assert constructs.label("for") == "for ciklus"
    assert constructs.label("bi:len") == "len()"
    assert constructs.label("meth:split") == ".split()"
    assert constructs.label("mod:json") == "json modul"
    assert constructs.is_known("bi:print") and not constructs.is_known("bi:nope")
    assert not constructs.is_known("forr")


def test_real_syllabus_is_valid_and_starts_from_zero() -> None:
    reg = registry.load(REPO / "content")
    syl = syllabus.load(REPO / "content")
    assert syllabus.validate(syl, reg) == []
    assert syl.available("P1", reg) == set(syl.introduces["P1"])
    assert "for" in syl.available("P5", reg) and "for" not in syl.available("P3", reg)
    assert syl.taught_by("mod:json") == "P10"


def test_syllabus_rejects_duplicates_and_unknown_ids(tmp_path: Path) -> None:
    (tmp_path / "syllabus.yaml").write_text(
        "schema: 1\nintroduces:\n  P1: [for, forr]\n  P2: [for]\n  Z9: [bi:len]\n", encoding="utf-8"
    )
    reg = registry.load(REPO / "content")
    found = syllabus.validate(syllabus.load(tmp_path), reg)
    assert "syllabus P1: unknown construct 'forr'" in found
    assert "syllabus: for is introduced by both P1 and P2" in found
    assert "syllabus: unknown chapter Z9" in found
