"""Two programs that both work, judged from five viewpoints (ADR 0037).

The reader judges first and then sees what the author thinks and why. Nothing is scored: which program is better
depends on what will change, so the reasons matter and not the letters.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from stacklab.core.parse import Node

ASPECTS = ("átlátható", "karbantartható", "bővíthető", "hatékony", "megbízható")
SIDES = ("A", "B", "egyforma")
LEAST = 3  # fewer viewpoints than this is an opinion, not a comparison
REASON = re.compile(rf"\s*({'|'.join(SIDES)}):\s*(.*)", re.S)


@dataclass(frozen=True)
class Comparison:
    of: tuple[str, str]
    names: tuple[str, str]
    answers: tuple[tuple[str, str], ...]  # viewpoint -> A, B or egyforma


def parse(n: Node) -> Comparison:
    """``of="ex1 ex2" names="Az egyik | A másik"`` and a list of ``**Viewpoint** B: reason``."""
    params = n.attrs["params"]
    of = params.get("of", "").split()
    if len(of) != 2 or of[0] == of[1]:
        raise ValueError("of= needs the ids of two examples")
    names = [x.strip() for x in params.get("names", "").split("|")]
    if len(names) != 2 or not all(names):
        raise ValueError('names= needs a short name for both, as "Az egyik | A másik"')
    lists = [c for c in n.children if c.type == "bullet_list"]
    if len(lists) != 1:
        raise ValueError("needs one list of viewpoints")
    answers = tuple(_answer(item) for item in lists[0].children)
    given = [a for a, _ in answers]
    if len(given) < LEAST or given != [a for a in ASPECTS if a in given]:
        raise ValueError(f"needs at least {LEAST} of these viewpoints, in this order: {', '.join(ASPECTS)}")
    return Comparison((of[0], of[1]), (names[0], names[1]), answers)


def _answer(item: Node) -> tuple[str, str]:
    inline = [x for x in item.walk() if x.type in ("strong", "text", "inline_code")]
    label = next((x for x in inline if x.type == "strong"), None)
    if label is None:
        raise ValueError("a viewpoint starts with its name in bold")
    inside = label.walk()
    name = "".join(x.text or "" for x in inside).strip()
    if name.lower() not in ASPECTS:
        raise ValueError(f"{name!r} is not a viewpoint; use {', '.join(ASPECTS)}")
    rest = "".join(x.text or "" for x in inline if all(x is not y for y in inside) and x.type != "strong")
    found = REASON.match(rest)
    if not found or len(found[2].split()) < LEAST:
        raise ValueError(f"{name}: write {', '.join(SIDES)}, a colon and the reason after the name")
    return name.lower(), found[1]


def problem(c: Comparison, nodes: list[Node]) -> str | None:
    """Both programs have to work, and to give the same: otherwise there is nothing to choose by quality."""
    seen = []
    for eid in c.of:
        code = next((x for x in nodes if _is(x, "python", "id", eid)), None)
        if code is None:
            return f"no python example {eid}"
        if code.attrs["params"].get("expect") == "error":
            return f"{eid} stops with an error; only working programs are compared"
        seen.append(
            [(x.text or "").strip() for x in nodes if _is(x, "output", "for", eid)]
            + sorted(
                f"{x.attrs['params'].get('name')}\n{x.text or ''}".strip()
                for x in nodes
                if _is(x, "file", "after", eid)
            )
        )
    if not seen[0] or seen[0] != seen[1]:
        return f"{c.of[0]} and {c.of[1]} have to give the same output"
    return None


def _is(n: Node, lang: str, key: str, value: str) -> bool:
    return n.type == "code" and n.attrs["lang"] == lang and n.attrs["params"].get(key) == value
