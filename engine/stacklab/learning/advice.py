"""What to do next: a short list for this learner, each step with its reason (ADR 0011, ADR 0017).

The rules are fixed and readable, in this order:

1. a new situation that was started and not finished;
2. the spaced review, if something is due today (ADR 0019);
3. a weak objective of a chapter already practised; one that the next chapter
   builds on comes first;
4. a situation the learner has not met, from the chapters already practised, or
   any situation if weeks have passed since an objective was solved (ADR 0031);
5. a challenge that was begun, or one not met yet, once all its chapters are
   practised (ADR 0025);
6. the chapter to read: the unfinished one, or the next one on the path.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

MAX_GAPS = 2


@dataclass(frozen=True)
class ChapterState:
    id: str
    number: int | None  # an insert from a private pack has none
    hu: str
    objectives: list[dict[str, Any]]  # the ``objectives`` of ``assess.assessment``
    started: bool = False
    practised: bool = False  # an exercise solved, or the post-test taken
    finished: bool = False  # the post-test taken, or every exercise settled
    failed: frozenset[str] = field(default_factory=frozenset)  # items whose last counted answer was wrong
    anchors: dict[str, str] = field(default_factory=dict)  # item -> anchor in the reader


def state(cid: str, number: int | None, hu: str, chapter: dict[str, Any], events: list[dict[str, Any]]) -> ChapterState:
    """The learner's state in one chapter. ``chapter`` holds ``items`` (assess.Item) and ``assessment``."""
    items, assessment, obs = chapter["items"], chapter["assessment"], chapter["observations"]
    exercises = [i.id for i in items if i.kind == "exercise" and i.checked]
    post = bool(assessment["tests"]["post"] and assessment["tests"]["post"]["done"])
    anchor = {"check": "kerdes", "exercise": "feladat", "exam": "feladat", "project": "feladat"}
    return ChapterState(
        id=cid,
        number=number,
        hu=hu,
        objectives=assessment["objectives"],
        started=any(e["kind"] not in ("start", "skip") for e in events),
        practised=post or any(o.correct for x in exercises for o in obs.get(x, [])),
        finished=post or (bool(exercises) and all(x in obs for x in exercises)),
        failed=frozenset(x for x, os in obs.items() if os and not os[-1].correct),
        anchors={i.id: f"{anchor[i.kind]}-{i.id}" for i in items if i.kind in anchor},
    )


def _article(n: int) -> str:
    """Az 1., A 2., Az 5.: the article follows how the number is said."""
    return "Az" if n == 1 or str(n)[0] == "5" else "A"


def _gap(c: ChapterState, builds_on: bool, following: ChapterState | None) -> dict[str, Any] | None:
    """The weakest measured objective of the chapter, with the item to go back to."""
    weak = [
        (o[side]["p"], side, o)
        for o in c.objectives
        for side in ("theory", "practice")
        if o[side]["n"] and o[side]["level"] == "weak"
    ]
    if not weak:
        return None
    _, side, o = min(weak, key=lambda w: w[0])
    items = o[side]["items"]
    target = next((x for x in items if x in c.failed and x in c.anchors), None)
    target = target or next((x for x in items if x in c.anchors), None)
    what, how = ("kérdésekből", "sikerült elsőre") if side == "theory" else ("feladatokból", "sikerült")
    n, right = o[side]["n"], o[side]["right"]
    counted = f"Az ide tartozó {what} " + (f"még egyik sem {how}." if right == 0 else f"{n} közül {right} {how}.")
    why = ""
    if builds_on and following:
        n = following.number
        why = f" {_article(n)} {n}. fejezet erre épül." if n else f" Erre épül: {following.hu}."
    return {
        "kind": "repeat",
        "chapter": c.id,
        "title": str(o["text"]).rstrip("."),
        "reason": counted + why,
        "link": f"/olvaso/{c.id}" + (f"#{c.anchors[target]}" if target else ""),
    }


def next_steps(
    chapters: list[ChapterState],
    ancestors: Callable[[str], set[str]],
    unfinished: dict[str, str] | None,
    fresh: int,
    review: int = 0,
    challenge: str | None = None,
    lasting: int = 0,
) -> list[dict[str, Any]]:
    """``unfinished``: item and title of an open situation. ``fresh``: how many situations are waiting unseen.

    ``challenge``: ``open`` if one was begun, ``new`` if an unseen one is waiting.
    ``lasting``: how many objectives were solved so long ago that another situation shows whether they stayed.
    ``review``: how many learned objectives are due for a question or a task today.
    """
    steps: list[dict[str, Any]] = []
    following = next((c for c in chapters if not c.finished), None)
    needed = ancestors(following.id) if following else set()
    if unfinished:
        steps.append(
            {
                "kind": "situation",
                "title": f"Félbehagyott helyzet: {unfinished['title']}",
                "reason": "A megkezdett kódod megvan, ott folytathatod.",
                "link": "/helyzetek",
            }
        )
    if review:
        steps.append(
            {
                "kind": "review",
                "title": "Ismételd át, amit korábban tanultál",
                "reason": f"{review} ismétlés esedékes ma. Ami nehezebben ment, hamarabb tér vissza.",
                "link": "/ismetles",
            }
        )
    practised = [c for c in chapters if c.practised]
    gaps = [
        (c.id not in needed, chapters.index(c), g)
        for c in practised
        if (g := _gap(c, c.id in needed, following)) is not None
    ]
    steps.extend(g for _, _, g in sorted(gaps, key=lambda x: x[:2])[:MAX_GAPS])
    if lasting and not unfinished:
        steps.append(
            {
                "kind": "situation",
                "title": "Nézd meg, mi maradt meg",
                "reason": f"{lasting} célnál legalább két hét telt el az első önálló megoldásod óta. Most is megy?",
                "link": "/helyzetek",
            }
        )
    elif fresh and not unfinished:
        steps.append(
            {
                "kind": "situation",
                "title": "Oldj meg egy új helyzetet",
                "reason": f"{fresh} gyakorlati feladat vár, amelyet még nem láttál, a már gyakorolt fejezetekből.",
                "link": "/helyzetek",
            }
        )
    if challenge:
        steps.append(
            {
                "kind": "challenge",
                "title": "Folytasd a megkezdett összetett feladatot"
                if challenge == "open"
                else "Oldj meg egy összetett feladatot",
                "reason": "A próbaeseteid, a terved és a kódod megvan."
                if challenge == "open"
                else "Több fejezet tudása kell hozzá, és neked kell eldöntened, melyiké.",
                "link": "/osszetett",
            }
        )
    if following:
        steps.append(
            {
                "kind": "chapter",
                "chapter": following.id,
                "title": f"{following.number}. {following.hu}" if following.number else following.hu,
                "reason": "Itt tartasz a tanulási úton." if following.started else "Ez a következő a tanulási úton.",
                "link": f"/olvaso/{following.id}",
            }
        )
    return steps
