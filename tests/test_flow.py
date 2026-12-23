"""The flowchart reader: a program and a plan written in Hungarian give the same picture (ADR 0032)."""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path
from typing import Any

import pytest

ROOT = Path(__file__).resolve().parents[1]
pytestmark = pytest.mark.skipif(shutil.which("node") is None, reason="node is needed only to build the web page")
SCRIPT = f"""
import {{ asComments, flowOf }} from "{(ROOT / "web/src/flow.ts").as_uri()}";
let s = ""; for await (const d of process.stdin) s += d;
const read = ([kind, text]) => kind === "comments" ? asComments(text) : flowOf(text, kind);
console.log(JSON.stringify(JSON.parse(s).map(read)));
"""


def _flow(*jobs: tuple[str, str]) -> list[Any]:
    run = subprocess.run(
        ["node", "--input-type=module", "-e", SCRIPT],
        input=json.dumps(jobs), capture_output=True, text=True, encoding="utf-8", check=False,
    )  # fmt: skip
    assert run.returncode == 0, run.stderr
    return json.loads(run.stdout)  # type: ignore[no-any-return]


def _shape(nodes: list[dict[str, Any]]) -> list[Any]:
    """Only the structure and the lines, without the words."""
    out: list[Any] = []
    for n in nodes:
        if n["kind"] == "choice":
            out.append(["choice", n["line"], _shape(n["yes"]), _shape(n["no"])])
        elif n["kind"] == "step":
            out.append(n["line"])
        else:
            out.append([n["kind"], n["line"], _shape(n["body"])])
    return out


PROGRAM = """szazalek = 85
if szazalek >= 90:
    print("KRITIKUS: 1")
elif szazalek >= 80:
    print("FIGYELEM")
else:
    print("OK")
for nev in nevek:
    print(nev)
print("kész")
"""
PLAN = """a foglaltság: 85
ha legalább 90:
    írd ki: KRITIKUS
különben ha legalább 80:
    írd ki, hogy FIGYELEM
különben:
    írd ki, hogy OK
minden névre:
    írd ki a nevet
írd ki, hogy kész
"""


def test_a_plan_and_its_program_have_the_same_shape() -> None:
    program, plan = _flow(("python", PROGRAM), ("plan", PLAN))
    assert _shape(program) == [1, ["choice", 2, [3], [["choice", 4, [5], [7]]]], ["loop", 8, [9]], 10]
    assert _shape(plan) == _shape(program)
    assert program[1]["text"] == "szazalek >= 90" and plan[1]["text"] == "legalább 90"


def test_a_colon_in_a_text_or_a_slice_opens_no_block() -> None:
    (nodes,) = _flow(
        ("python", 'if s[1:3] == "ab:cd": print("ez: az")\nd = {"a": 1}\nt = f(1,\n      2)\nu = 3  # if uj:\n')
    )
    assert _shape(nodes) == [["choice", 1, [1], []], 2, 3, 5]
    assert nodes[0]["text"] == 's[1:3] == "ab:cd"' and nodes[0]["yes"][0]["text"] == 'print("ez: az")'
    assert nodes[2]["text"] == "t = f(1, 2)" and nodes[3]["text"] == "u = 3"


def test_a_loose_plan_is_still_read() -> None:
    """A beginner writes bullets, forgets the colon, or puts everything on one line."""
    loose = (
        "1. kérd be a kort\n- ha 18 alatti\n    állj meg\n- Ha beteg: hívd fel\n- hányan vannak\n- ha kész, írd ki\n"
    )
    (nodes,) = _flow(("plan", loose))
    assert _shape(nodes) == [1, ["choice", 2, [3], []], ["choice", 4, [4], []], 5, 6]
    assert nodes[0]["text"] == "kérd be a kort" and nodes[1]["yes"][0]["stops"] is True


def test_the_plan_goes_into_the_editor_as_comments() -> None:
    (text,) = _flow(("comments", "1. kérd be\n\nha nagy:\n    - írd ki\n"))
    assert text == "# kérd be\n# ha nagy:\n    # írd ki"


def test_every_program_of_the_chapters_can_be_read() -> None:
    from stacklab.core.parse import parse_chapter

    jobs = [
        ("python", n.text or "")
        for f in sorted((ROOT / "content" / "packs").glob("*/*/chapter.md"))
        for n in parse_chapter(f.read_text(encoding="utf-8")).body.walk()
        if n.type == "code" and n.attrs["lang"] == "python"
    ]
    assert len(_flow(*jobs)) == len(jobs) > 300
