"""The memory picture of the step view: names, objects and the arrows between them."""

from __future__ import annotations

import json
import shutil
import subprocess
import textwrap
from pathlib import Path
from typing import Any

import pytest

from stacklab.lab import trace

ROOT = Path(__file__).resolve().parents[1]


def _pictures(code: str) -> list[tuple[int, dict[str, Any] | None]]:
    t = trace.trace(textwrap.dedent(code))
    assert t["error"] is None, t["error"]
    return [(v["line"], None if v["memory"] is None else t["memory"][v["memory"]]) for v in t["views"]]


def _arrows(picture: dict[str, Any], frame: int = 0) -> dict[str, Any]:
    return {name: cell.get("to", cell.get("text")) for name, cell in picture["frames"][frame]["names"]}


def test_two_names_of_one_list_point_to_one_box() -> None:
    drawn = _pictures("a = [1, 2]\nb = a\nc = a[:]\nb.append(3)\n")
    last = drawn[-1][1]
    assert last is not None and _arrows(last) == {"a": 0, "b": 0, "c": 1}
    assert [[c["text"] for _, c in o["cells"]] for o in last["objects"]] == [["1", "2", "3"], ["1", "2"]]


def test_a_shallow_copy_shares_the_inner_lists() -> None:
    last = _pictures("tabla = [[1], [2]]\nmasolat = list(tabla)\n")[-1][1]
    assert last is not None
    outer, copy = (last["objects"][_arrows(last)[n]] for n in ("tabla", "masolat"))
    assert outer is not copy and outer["cells"] == copy["cells"], "the same arrows start from both"


def test_a_parameter_points_to_the_list_of_the_caller() -> None:
    drawn = dict(_pictures("def f(items):\n    items.append(1)\n\nnevek = []\nf(nevek)\n"))
    inside = drawn[2]
    assert inside is not None and [f["name"] for f in inside["frames"]] == ["<modul>", "f"]
    assert _arrows(inside, 0)["nevek"] == _arrows(inside, 1)["items"]


def test_what_cannot_change_is_written_out() -> None:
    assert [p for _, p in _pictures("a = 5\nb = a\nc = ('db01', (1, 2))\n")] == [None, None, None]
    last = _pictures("t = ('db01', [1])\nsor = [('web01', 73)]\n")[-1][1]
    assert last is not None
    assert [o["kind"] for o in last["objects"]] == ["tuple", "list", "list"], "a list inside a tuple can change"
    assert last["objects"][2]["cells"] == [["0", {"text": "('web01', 73)"}]]


def test_a_list_in_itself_and_a_long_one_are_drawn_once_and_cut() -> None:
    last = _pictures("a = list(range(100_000))\ne = []\ne.append(e)\n")[-1][1]
    assert last is not None
    long, own = last["objects"]
    assert (long["size"], len(long["cells"])) == (100_000, 12)
    assert own["cells"] == [["0", {"to": 1}]]


def test_drawing_does_not_call_the_methods_of_the_learner() -> None:
    code = """\
    class Zajos(list):
        def __iter__(self):
            print("bejárás")
            return super().__iter__()
        def __len__(self):
            print("hossz")
            return super().__len__()

    z = Zajos([1, 2])
    kesz = True
    """
    t = trace.trace(textwrap.dedent(code))
    assert t["error"] is None and t["stdout"] == ""
    assert t["memory"][-1]["objects"][-1] == {
        "type": "Zajos", "kind": "list", "size": 2, "cells": [["0", {"text": "1"}], ["1", {"text": "2"}]],
    }  # fmt: skip


def test_is_keeps_the_names_because_equal_lists_look_the_same() -> None:
    t = trace.trace("a = [1]\nb = [1]\nn = None\nprint(a is b, n is None, a == b)\n")
    rows = [r["expr"] for r in t["views"][-1]["rows"]]
    assert rows[:3] == ["a is b", "None is None", "[1] == [1]"]


@pytest.mark.skipif(shutil.which("node") is None, reason="node is needed only to build the web page")
def test_the_page_names_who_shares_a_box() -> None:
    picture = {
        "frames": [
            {"name": "<modul>", "names": [["a", {"to": 0}], ["b", {"to": 1}], ["n", {"text": "5"}]]},
            {"name": "f", "names": [["items", {"to": 0}]]},
        ],
        "objects": [
            {"kind": "list", "cells": [["0", {"to": 2}], ["1", {"to": 0}]]},
            {"kind": "list", "cells": [["0", {"text": "1"}]]},
            {"kind": "dict", "cells": []},
        ],
    }
    script = f"""
    import {{ arrow, columnsOf, namesOf, upright }} from "{(ROOT / "web/src/memory.ts").as_uri()}";
    const box = (left, right, top, bottom) => ({{ left, right, top, bottom }});
    console.log(JSON.stringify([
      namesOf({json.dumps(picture)}),
      arrow(box(90, 100, 0, 10), box(200, 300, 40, 80)),
      arrow(box(290, 300, 100, 110), box(200, 320, 40, 80)),
      arrow(box(90, 100, 0, 10), box(200, 300, 40, 80), 150),
      columnsOf({json.dumps(picture)}),
      {json.dumps(picture)}.objects.map(upright),
    ]));
    """
    run = subprocess.run(
        ["node", "--input-type=module", "-e", script], capture_output=True, encoding="utf-8", check=False
    )
    assert run.returncode == 0, run.stderr
    names, right, back, past, columns, standing = json.loads(run.stdout)
    assert names == [["a", "items (f)"], ["b"], []]
    assert columns == [[0, 1], [2]] and standing == [True, False, True]
    assert right.startswith("M100 5 ") and right.endswith(" 200 52")
    assert past.startswith("M100 5 H150 C"), "it goes straight to the edge of its column, past a wider box above"
    assert back.startswith("M300 105 ") and back.endswith(" 320 52"), (
        "a box in the same column is entered from the right"
    )
