"""The Ctrl+K list must not give an answer away (it did until v0.3.5). Node runs the page's own function."""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import pytest

from stacklab.assess import _walk
from stacklab.core.parse import parse_chapter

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
