"""Values of an example that the reader changes on the spot: the page and the checks must follow the same rules."""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import pytest

from stacklab.core import knobs
from stacklab.core.parse import parse_chapter
from stacklab.qa.runner import run_examples

ROOT = Path(__file__).resolve().parents[1]
CODE = """zarolva = True
nev = "web01"
szazalek = 85.0  # a lemez foglaltsága
if szazalek >= 90:
    print(nev, "KRITIKUS")
else:
    print(nev, "OK")
"""
VARY = "szazalek:0:100:0.5, nev:web01|db é|, zarolva:False|True"


def test_the_ends_and_the_middle_of_a_range_are_tried() -> None:
    szazalek, nev, zarolva = knobs.parse(VARY)
    assert szazalek.samples() == ["0.0", "50.0", "100.0"]
    assert nev.samples() == ['"web01"', '"db é"', '""']
    assert zarolva.samples() == ["False", "True"]


@pytest.mark.parametrize("spec", ["szazalek", "szazalek:5", "x:9:1", "x:a:b", "2x:1:5"])
def test_a_mistyped_range_is_refused(spec: str) -> None:
    with pytest.raises(ValueError):
        knobs.parse(spec)


def test_only_a_plain_value_can_be_changed() -> None:
    assert knobs.with_value(CODE, "szazalek", "12.5").splitlines()[2] == "szazalek = 12.5  # a lemez foglaltsága"
    for name, code in (("x", "x = 1\nx = 2\n"), ("x", "x = y + 1\n"), ("nincs", CODE)):
        with pytest.raises(ValueError):
            knobs.with_value(code, name, "3")


@pytest.mark.skipif(shutil.which("node") is None, reason="node is needed only to build the web page")
def test_the_page_changes_the_program_the_same_way() -> None:
    script = f"""
import {{ knobsOf, valueIn, withValue }} from "{(ROOT / "web/src/knobs.ts").as_uri()}";
const [code, vary, tried] = JSON.parse(await new Promise((ok) => {{
  let s = ""; process.stdin.on("data", (d) => (s += d)); process.stdin.on("end", () => ok(s)); }}));
const ks = knobsOf(vary);
console.log(JSON.stringify(ks.map((k, i) => tried[i].map((v) => {{
  const next = withValue(code, k, v); return [next, valueIn(next, k.name)]; }}))));
"""
    ks = knobs.parse(VARY)
    tried = [["0", "50", "100"], list(ks[1].options), list(ks[2].options)]
    run = subprocess.run(
        ["node", "--input-type=module", "-e", script],
        input=json.dumps([CODE, VARY, tried]), capture_output=True, text=True, encoding="utf-8", check=False,
    )  # fmt: skip
    assert run.returncode == 0, run.stderr
    for knob, texts, got in zip(ks, tried, json.loads(run.stdout), strict=True):
        assert [g[0] for g in got] == [knobs.with_value(CODE, knob.name, v) for v in knob.samples()]
        assert [g[1] for g in got] == (texts if knob.options else knob.samples())


@pytest.mark.parametrize(
    ("vary", "problem"),
    [
        ("n:1:9", ""),
        ("n:0:9", "the program fails with n = 0: ZeroDivisionError: integer division or modulo by zero"),
        ("n:1:9, m:1:3", "m changes nothing in the output"),
    ],
)
def test_qa_runs_the_program_with_the_offered_values(vary: str, problem: str) -> None:
    text = f'---\nid: P1\n---\n```python id=ex1 vary="{vary}"\nn = 4\nm = 2\nprint(20 // n)\n```\n'
    (run,) = run_examples(list(parse_chapter(text).body.walk()), 5.0)
    assert (run.problem or "").removeprefix("vary=: ") == problem


def test_a_value_may_matter_only_beside_another_one() -> None:
    code = "zart = True\nbent = False\nprint(bent and not zart)"
    text = f'---\nid: P1\n---\n```python id=ex1 vary="zart:False|True, bent:False|True"\n{code}\n```\n'
    (run,) = run_examples(list(parse_chapter(text).body.walk()), 5.0)
    assert not run.problem
