"""Can every objective be measured, and can every learner reach it? (ADR 0024)

Two made-up learners go through each chapter, with the real measurement code:

- one gets everything right at first, then keeps reviewing;
- the other gets everything wrong at first and looks at every solution, then
  learns it: right answers in the later reviews, and new variants of the
  situations solved days later.

Both must end with every objective mastered. An objective that one of them
cannot reach is a mistake in the material or in the rules of the measurement,
not in the learner.
"""

from __future__ import annotations

from collections.abc import Iterable
from datetime import date, timedelta
from typing import Any

from stacklab.core.standard import NOT_REWORKED
from stacklab.learning import assess, situations

ROUNDS = 6  # reviews and later variants; the reviews of ADR 0019 reach this in about five months
MIN_STORIES = 2  # one story shows that the story is known; the second, that the skill is (ADR 0031)
# Objectives about explaining and weighing up, with no program or output to judge. Each needs its reason here.
QUESTIONS_ONLY = {
    "U1.o1": "explains how a language model works",
    "U1.o2": "explains sampling settings; the calculation is a worked example",
    "U1.o4": "weighs up what a grammar guarantees",
    "U1.o6": "analyses one real bug of the case study",
}


def _ts(day: int) -> str:
    return f"{date(2027, 1, 1) + timedelta(days=day)}T12:00:00Z"


def _outcomes(
    cid: str, meta: dict[str, Any], items: list[assess.Item], known: Iterable[situations.Situation], first: bool
) -> list[dict[str, Any]]:
    events: list[dict[str, Any]] = []
    tasks: list[dict[str, Any]] = []

    def add(log: list[dict[str, Any]], item: str, kind: str, day: int, **payload: Any) -> None:
        log.append({"chapter": cid, "item": item, "kind": kind, "payload": payload, "ts": _ts(day)})

    for i in items:
        if i.kind in ("check", "prediction"):
            add(events, i.id, "answer", 0, correct=first)
        elif i.checked and first:
            add(events, i.id, "check", 0, passed=True)
        elif i.checked:
            add(events, i.id, "reveal", 0)
            if i.folder:  # the same task again in a new folder, days later
                add(events, i.id, "check", situations.REPAIR_DAYS + 1, passed=True)
    mine = [s for s in known if any(o.startswith(f"{cid}.") for o in s.objectives)]
    for n in range(ROUNDS + 1):
        day = n * (situations.REPAIR_DAYS + 1)
        for i in items if n else []:
            if i.kind == "check" and i.options:
                add(events, i.id, "review", day, correct=True)
        for s in mine:
            item = situations.item_id(s.id, n)
            add(tasks, item, "start", day)
            if n or first:
                add(tasks, item, "check", day, passed=True)
            else:
                add(tasks, item, "reveal", day)
    by_id = {s.id: s for s in mine}
    settled = [
        assess.Settled(
            a.situation,
            by_id[a.situation].objectives,
            a.outcome == "solved",
            a.new,
            a.ts,
            a.repair,
            by_id[a.situation].reads,
        )
        for a in situations.attempts(tasks)
    ]
    covered: dict[str, set[str]] = {}
    for s in mine:
        for o in s.objectives:
            covered.setdefault(o, set()).add(s.id)
    return assess.mastery(
        {**meta, "id": cid}, items, assess.observations(events, items), settled, covered, assess.own_work(events, items)
    )


def problems(cid: str, meta: dict[str, Any], body: dict[str, Any], known: Iterable[situations.Situation]) -> list[str]:
    """What keeps an objective of the chapter from being measured or mastered."""
    items, known = assess.items(body), list(known)
    out = []
    for o in meta.get("objectives") or []:
        full = f"{cid}.{o.get('id')}"
        if full not in QUESTIONS_ONLY and not any(full in s.objectives for s in known):
            out.append(f"objective {full} has no situation: only questions of the chapter show whether it is known")
        elif full not in QUESTIONS_ONLY and cid not in NOT_REWORKED:
            stories = [s.id for s in known if full in s.objectives]
            if len(stories) < MIN_STORIES:
                out.append(f"objective {full} has one situation only ({stories[0]}): it needs a different one too")
        if not o.keys() & {"writes", "own_work"} and any(full in s.objectives and s.reads for s in known):
            out.append(
                f"objective {full} has a reading situation: say `writes: true` if it promises that the learner makes "
                "something, or `writes: false` if reading shows all of it"
            )
    for first, who in ((True, "gets everything right"), (False, "gets everything wrong at first and learns it later")):
        for row in _outcomes(cid, meta, items, known, first):
            if row["missing"]:
                missing = ", ".join(row["missing"])
                out.append(f"objective {cid}.{row['id']}: a learner who {who} never masters it (missing: {missing})")
    return out
