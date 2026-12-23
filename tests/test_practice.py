"""The solution in pieces and the trace table (ADR 0033)."""

import textwrap

from stacklab.lab import table
from stacklab.learning import puzzle

REFERENCE = """def nagyok(szamok):
    jo = []
    for x in szamok:
        if x >= 10:
            jo.append(x)
    return jo


print(nagyok([3, 10]))
"""
STARTER = "def nagyok(szamok):\n    return []\n\n\nprint(nagyok([3, 10]))\n"
LOOP = "osszeg = 0\nfor i in range(1, 4):\n    osszeg += i\nprint(osszeg)\n"


def test_the_given_lines_stay_and_a_wrong_line_hides_among_the_pieces() -> None:
    made = puzzle.make(REFERENCE, STARTER, [REFERENCE.replace(">= 10", "> 10")], "a")
    assert made is not None
    assert (made["before"], made["after"]) == ("def nagyok(szamok):", "print(nagyok([3, 10]))")
    right = ["jo = []", "for x in szamok:", "if x >= 10:", "jo.append(x)", "return jo"]
    assert sorted(made["pieces"]) == sorted([*right, "if x > 10:"])
    assert [p for p in made["pieces"] if p in right] != right
    placed = [textwrap.indent(t, "    " * d) for t, d in zip(right, (1, 1, 2, 3, 1), strict=True)]
    assert puzzle.right_so_far(REFERENCE, made["before"], placed) == 5
    placed[3] = "        jo.append(x)"
    assert puzzle.right_so_far(REFERENCE, made["before"], placed) == 3


def test_a_table_is_judged_by_a_real_run() -> None:
    t = table.parse({"watch": "i, osszeg", "line": "3", "first": "1 | 1"}, LOOP)
    right = table.rows(t, LOOP)
    assert right == [["1", "1"], ["2", "3"], ["3", "6"]]
    assert table.problem(t, right) is None
    assert table.judge(right, [["1", "1"], ["2", "3"]]) == {"cells": [[True] * 2] * 2, "count": "few", "done": False}
    assert table.judge(right, [*right, ["4", "10"]])["count"] == "many"  # type: ignore[list-item]
    assert table.judge(right, [["1", "1"], ["2", "2"], ["3", "6"]])["cells"][1] == [True, False]
    assert table.judge(right, right)["done"]  # type: ignore[arg-type]


def test_a_value_may_be_written_in_more_than_one_way() -> None:
    assert table.alike("[1,2]", "[1, 2]")
    assert table.alike("web", "'web'")
    assert table.alike("2,5", "2.5")
    assert table.alike("igaz", "True")
    assert table.alike("nincs", None)
