"""What the learner sees instead of an internal id: "3. kérdés", "2. példa" (ADR 0032).

An id such as ``k-valaszt-in`` can give the answer away, and says nothing to a reader.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterable

from stacklab.core.parse import Node

EXAMPLE_LINK, TASK_LINK = "example:", "task:"
ALONE = {"exam": "vizsgafeladat", "project": "projekt"}


def names(nodes: Iterable[Node]) -> dict[str, str]:
    """Id -> name of every example, question and task, numbered in reading order."""
    seen: Counter[str] = Counter()
    out: dict[str, str] = {}
    for n in nodes:
        params = n.attrs.get("params") or {}
        cid = params.get("id")
        if not cid:
            continue
        if n.type == "code" and n.attrs.get("lang") in ("python", "terminal"):
            word = "példa"
        elif n.type == "directive" and n.attrs["name"] == "check":
            word = "kérdés"
        elif n.type == "directive" and n.attrs["name"] == "exercise":
            word = "próba" if params.get("ladder") == "try" else "feladat"
        elif n.type == "directive" and n.attrs["name"] == "trace":
            word = "követőtábla"
        elif n.type == "directive" and n.attrs["name"] == "compare":
            word = "összehasonlítás"
        elif n.type == "directive" and n.attrs["name"] in ALONE:
            out[cid] = ALONE[n.attrs["name"]]
            continue
        else:
            continue
        seen[word] += 1
        out[cid] = f"{seen[word]}. {word}"
    return out
