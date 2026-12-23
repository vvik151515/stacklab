"""The Ctrl+K list must not give an answer away (it did until v0.3.5). Node runs the page's own function."""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import pytest

from stacklab.core.parse import parse_chapter
from stacklab.lab import trace
from stacklab.learning.assess import _walk

ROOT = Path(__file__).resolve().parents[1]
LABELS = (ROOT / "web" / "src" / "labels.ts").as_uri()
SCRIPT = f"""
import {{ jumpLabel }} from "{LABELS}";
let text = "";
for await (const part of process.stdin) text += part;
console.log(JSON.stringify(JSON.parse(text).map((n) => jumpLabel(n, "3. kérdés"))));
"""


@pytest.mark.skipif(shutil.which("node") is None, reason="node is needed only to build the web page")
def test_the_jump_list_shows_no_answer() -> None:
    nodes = [
        n
        for file in sorted((ROOT / "content" / "packs").glob("*/*/chapter.md"))
        for n in _walk(parse_chapter(file.read_text(encoding="utf-8")).body.to_dict())
        if n.get("type") == "directive" and n.get("attrs", {}).get("name") in ("check", "exercise", "exam", "project")
    ]
    assert len(nodes) > 100
    run = subprocess.run(
        ["node", "--input-type=module", "-e", SCRIPT],
        input=json.dumps(nodes),
        capture_output=True,
        encoding="utf-8",
        check=False,
    )
    assert run.returncode == 0, run.stderr
    labels = json.loads(run.stdout)
    assert len(labels) == len(nodes) and all(": " in x for x in labels)
    assert [x for x in labels if "[x]" in x.lower() or "[ ]" in x] == []


NESTED = """x = 95
if x >= 90:
    print("a")
elif x >= 80:
    print("b")
else:
    print("c")
if x < 5:
    if x < 2:
        print("d")
"""


@pytest.mark.skipif(shutil.which("node") is None, reason="node is needed only to build the web page")
def test_a_false_condition_and_one_never_examined_are_told_apart() -> None:
    script = f"""
import {{ decisions, lineMarks, skipNote, verdictOf }} from "{LABELS}";
let s = ""; for await (const d of process.stdin) s += d;
const {{ views, code }} = JSON.parse(s);
const marks = lineMarks(views, views.length);
console.log(JSON.stringify([
  code.split("\\n").map((l, i) => [verdictOf(marks.get(i + 1), l), skipNote(marks.get(i + 1), l) ?? ""]),
  decisions(views, code)]));
"""
    views = trace.trace(NESTED)["views"]
    run = subprocess.run(
        ["node", "--input-type=module", "-e", script],
        input=json.dumps({"views": views, "code": NESTED}),
        capture_output=True, text=True, encoding="utf-8", check=False,
    )  # fmt: skip
    assert run.returncode == 0, run.stderr
    lines, story = json.loads(run.stdout)
    assert [v for v, _ in lines[:10]] == ["", "igaz", "", "nem vizsgálta", "", "", "", "hamis", "nem vizsgálta", ""]
    assert "a 2. sor feltétele már igaz volt" in lines[3][1]
    assert lines[4][1] == "Kimaradt, mert a 2. sor feltétele igaz, és egy elágazásból csak egy ág fut le."
    assert "a 8. sor feltétele hamis" in lines[8][1] and "nem vizsgálta meg" in lines[8][1]
    assert [(d["line"], d["text"], d["test"]) for d in story] == [(2, "95 >= 90", True), (8, "95 < 5", False)]
    assert "A többi feltételt már meg sem nézi" in story[0]["note"]


@pytest.mark.skipif(shutil.which("node") is None, reason="node is needed only to build the web page")
def test_a_prediction_names_its_example_as_the_page_does() -> None:
    """The heading said "a(z) ex2 példához" until v0.4.1: an internal id, and no article (casebook C071)."""
    script = f"""
import {{ toExample }} from "{LABELS}";
console.log(JSON.stringify([toExample("2. példa"), toExample("5. példa"), toExample(undefined)]));
"""
    run = subprocess.run(
        ["node", "--input-type=module", "-e", script], capture_output=True, encoding="utf-8", check=False
    )
    assert run.returncode == 0, run.stderr
    assert json.loads(run.stdout) == ["a 2. példához", "az 5. példához", "a példához"]
    for file in (ROOT / "web" / "src").rglob("*.tsx"):
        assert "a(z)" not in file.read_text(encoding="utf-8"), file.name


def test_no_text_for_the_learner_leaves_the_article_open() -> None:
    """Chapters, situations and check messages said "a(z) 11. napon" until v0.4.1."""
    files = [*(ROOT / "content").rglob("*.md"), *(ROOT / "content").rglob("*.py"), *(ROOT / "content").rglob("*.yaml")]
    files += (ROOT / "engine").rglob("*.py")
    assert len(files) > 500
    assert [f.name for f in files if "a(z)" in f.read_text(encoding="utf-8")] == []
