"""The focus mode's paging, run by Node, and what must not get on paper."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest

SRC = Path(__file__).resolve().parents[1] / "web" / "src"


@pytest.mark.skipif(shutil.which("node") is None, reason="node is needed only to build the web page")
def test_paging_covers_the_whole_chapter_and_stops_at_its_ends() -> None:
    script = f"""
import {{ leafFor, leavesOf, neighbours }} from "{(SRC / "leaves.ts").as_uri()}";
const all = leavesOf([{{ anchor: "a", text: "A" }}, {{ anchor: "b", text: "B" }}]);
const walk = [];
for (let l = all[0]; l; l = neighbours(all, l.id).after) walk.push(l.id);
const back = [];
for (let l = all[all.length - 1]; l; l = neighbours(all, l.id).before) back.push(l.id);
console.log(JSON.stringify([walk, back, leafFor(all, "b").id, leafFor(all, "").id, neighbours(all, "nincs").at]));
"""
    run = subprocess.run(
        ["node", "--input-type=module", "-e", script], capture_output=True, encoding="utf-8", check=False
    )
    assert run.returncode == 0, run.stderr
    order = ["eleje", "a", "b", "vege"]
    assert json.loads(run.stdout) == [order, order[::-1], "b", "eleje", 0]


def test_hints_and_results_stay_off_the_paper() -> None:
    css = (SRC / "styles" / "print.css").read_text(encoding="utf-8")
    hidden = re.search(r"([^{}]*)\{ display: none !important; \}", css)
    assert hidden is not None
    # .hints holds the hints and the worked solution, .chapter-test the answered tests
    for name in (".hints", ".chapter-test", ".output", ".feedback", ".rail", ".focus-bar"):
        assert re.search(rf"{re.escape(name)}\b", hidden[1]), name
    assert ".leaf[hidden] { display: block !important; }" in css, "the focus mode would print one section only"
