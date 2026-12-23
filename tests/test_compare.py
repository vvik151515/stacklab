"""Two working programs, judged from five viewpoints (ADR 0037)."""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import pytest

from stacklab import registry
from stacklab.core import compare, standard
from stacklab.core.parse import Node, parse_chapter

ROOT = Path(__file__).resolve().parents[1]
LABELS = (ROOT / "web" / "src" / "labels.ts").as_uri()

PAIR = """
```python id=ex1 level=1
print(1 + 1)
```

```output for=ex1
2
```

```python id=ex2 level=1
print(2)
```

```output for=ex2
{second}
```

:::compare id=ke-x of="{of}" names="Az egyik | A másik"
Melyik?

{rows}
:::
"""
ROWS = """- **Átlátható** B: Nincs benne `számolás`, csak az eredmény.
- **Bővíthető** A: Itt látszik, miből lett a kettő.
- **Megbízható** egyforma: Bemenet nélkül mindig ugyanaz történik."""


def chapter(rows: str = ROWS, of: str = "ex1 ex2", second: str = "2") -> tuple[Node, list[Node]]:
    text = "---\nid: P1\n---\n\n# X\n" + PAIR.format(rows=rows, of=of, second=second)
    nodes = list(parse_chapter(text).body.walk())
    return next(n for n in nodes if n.type == "directive"), nodes


def test_a_comparison_names_two_programs_and_gives_a_verdict_for_each_viewpoint() -> None:
    n, nodes = chapter()
    c = compare.parse(n)
    assert c.of == ("ex1", "ex2") and c.names == ("Az egyik", "A másik")
    assert c.answers == (("átlátható", "B"), ("bővíthető", "A"), ("megbízható", "egyforma"))
    assert compare.problem(c, nodes) is None


@pytest.mark.parametrize(
    ("rows", "of", "says"),
    [
        (ROWS, "ex1", "two examples"),
        (ROWS, "ex1 ex1", "two examples"),
        (ROWS.replace("**Bővíthető**", "**Szép**"), "ex1 ex2", "not a viewpoint"),
        (ROWS.replace(" A: ", " C: "), "ex1 ex2", "a colon and the reason"),
        (ROWS.replace("Itt látszik, miből lett a kettő.", "Jobb."), "ex1 ex2", "the reason"),
        ("\n".join(ROWS.split("\n")[:2]), "ex1 ex2", "at least 3"),
        ("\n".join(reversed(ROWS.split("\n"))), "ex1 ex2", "in this order"),
    ],
)
def test_what_is_wrong_with_a_comparison_is_told(rows: str, of: str, says: str) -> None:
    with pytest.raises(ValueError, match=says):
        compare.parse(chapter(rows, of)[0])


def test_only_programs_that_do_the_same_are_compared() -> None:
    n, nodes = chapter(second="3")
    assert "same output" in str(compare.problem(compare.parse(n), nodes))
    n, nodes = chapter(of="ex1 ex9")
    assert compare.problem(compare.parse(n), nodes) == "no python example ex9"


def test_a_later_chapter_with_many_programs_is_asked_for_a_comparison() -> None:
    reg = registry.load(ROOT / "content")
    program = "```python solves=gy-{}\nprint(1)\n```\n\n"
    five = list(parse_chapter("# X\n\n" + "".join(program.format(i) for i in range(5))).body.walk())

    def advice(cid: str, nodes: list[Node]) -> list[str]:
        rep = standard.StandardReport()
        standard._judging(rep, nodes, reg.chapter(cid), reg)
        return [a for a in rep.advice if ":::compare" in a]

    assert len(advice("P9", five)) == 1 and len(advice("P8", five)) == 1
    assert advice("P7", five) == []  # the five questions are not taught yet
    assert advice("P9", five[:4]) == []
    assert advice("P9", [*five, *chapter()[1]]) == []


@pytest.mark.skipif(shutil.which("node") is None, reason="node is needed only to build the web page")
def test_the_reader_reads_the_same_verdicts_and_has_a_question_for_every_viewpoint() -> None:
    items, right = [], []
    for file in [None, *sorted((ROOT / "content" / "packs").glob("*/*/chapter.md"))]:
        nodes = chapter()[1] if file is None else parse_chapter(file.read_text(encoding="utf-8")).body.walk()
        for n in nodes:
            if n.type == "directive" and n.attrs["name"] == "compare":
                right += [list(a) for a in compare.parse(n).answers]
                items += [li.to_dict() for c in n.children if c.type == "bullet_list" for li in c.children]
    script = f"""
import {{ VIEWPOINTS, viewpoint, textOf }} from "{LABELS}";
let s = ""; for await (const d of process.stdin) s += d;
const rows = JSON.parse(s).map(viewpoint);
console.log(JSON.stringify([Object.keys(VIEWPOINTS), rows.map((r) => [r.name, r.side, r.why.map(textOf).join("")])]));
"""
    run = subprocess.run(
        ["node", "--input-type=module", "-e", script],
        input=json.dumps(items),
        capture_output=True,
        encoding="utf-8",
        check=False,
    )
    assert run.returncode == 0, run.stderr
    names, rows = json.loads(run.stdout)
    assert tuple(names) == compare.ASPECTS
    assert [r[:2] for r in rows] == right and len(right) >= 8
    assert rows[0][2] == "Nincs benne számolás, csak az eredmény."
