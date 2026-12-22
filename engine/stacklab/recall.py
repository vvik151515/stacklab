"""Spaced review: which learned objectives to ask again, and when (ADR 0019).

A Leitner box per objective and side (theory, practice), computed from the
event log alone, so the schedule can be recomputed and explained:

- the first answer puts the objective into box 1;
- a right answer on or after the due day moves it one box up;
- a right answer before the due day changes nothing: it shows short-term memory;
- a right answer the learner marked as a guess keeps the box, and the wait starts again;
- a wrong answer puts it back into box 1.

The box gives the number of days until the next question.

A solved exercise also comes back, to be written again without the old
solution (ADR 0026). It is a known task, so it is no evidence for a level.
"""

from __future__ import annotations

from collections.abc import Collection, Iterable, Sequence
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from typing import Any

from stacklab.assess import TASKS, Item, Observation

INTERVALS = (1, 3, 7, 16, 35, 90)  # days to wait in box 1, 2, …
REBUILD_DAYS = (7, 30)  # a solved exercise comes back after the first, a rewritten one after the second
REBUILD_PREFIX = "ujra-"  # the new version is saved under this, so the old one stays
SESSION = 8  # questions in one sitting; the rest stays due


@dataclass(frozen=True)
class Answer:
    day: date
    correct: bool
    guessed: bool = False


@dataclass(frozen=True)
class Card:
    chapter: str
    objective: str  # within the chapter: "o3"
    side: str  # theory | practice
    box: int
    due: date

    @property
    def full(self) -> str:
        return f"{self.chapter}.{self.objective}"


@dataclass(frozen=True)
class Question:
    chapter: str
    item: Item
    card: Card


def local_day(ts: str) -> date:
    """The learner's calendar day of a stored UTC time stamp."""
    return datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone().date()


def place(answers: Iterable[Answer]) -> tuple[int, date] | None:
    """The box and the due day after the answers, given in time order; ``None`` before the first one."""
    box, due = 0, date.min
    for a in answers:
        if box == 0 or not a.correct:
            box = 1
        elif a.day < due:
            continue
        elif not a.guessed:
            box = min(box + 1, len(INTERVALS))
        due = a.day + timedelta(days=INTERVALS[box - 1])
    return (box, due) if box else None


def cards(
    chapter: str, items: Sequence[Item], obs: dict[str, list[Observation]], practice: dict[str, list[Answer]]
) -> list[Card]:
    """The objectives of a chapter that have been answered and can be asked again.

    ``practice`` holds the outcomes of the situations per objective; an
    objective is in it, possibly with an empty list, if it has a situation.
    """
    by_id = {i.id: i for i in items}
    seen = sorted(((o.ts, by_id[o.item], o) for os in obs.values() for o in os if o.phase != "pre"), key=lambda x: x[0])
    askable = {o for i in items if i.kind == "check" and i.options for o in i.objectives}
    out = []
    for objective in sorted({o for i in items for o in i.objectives}):
        theory = [
            Answer(local_day(ts), o.correct, o.guessed)
            for ts, i, o in seen
            if i.kind in ("check", "prediction") and objective in i.objectives
        ]
        placed = place(theory) if objective in askable else None
        if placed:
            out.append(Card(chapter, objective, "theory", *placed))
        if objective in practice:
            done = [
                Answer(local_day(ts), o.correct)
                for ts, i, o in seen
                if i.kind == "exercise" and objective in i.objectives
            ]
            placed = place(sorted([*done, *practice[objective]], key=lambda a: a.day))
            if placed:
                out.append(Card(chapter, objective, "practice", *placed))
    return out


def due(all_cards: Iterable[Card], today: date) -> list[Card]:
    """The cards to ask today: the lowest box first, then the one waiting longest."""
    return sorted((c for c in all_cards if c.due <= today), key=lambda c: (c.box, c.due, c.chapter, c.objective))


def questions(
    waiting: Sequence[Card],
    items: dict[str, Sequence[Item]],
    last: dict[tuple[str, str], str],
    missed: Collection[tuple[str, str]] = (),
) -> list[Question]:
    """One question for each due theory card; a question that covers two of them is asked once.

    ``last`` is when each question (chapter, id) was last answered. The one
    not seen for the longest time is asked, so the questions rotate. A question
    whose last answer was wrong (``missed``) comes before the others.
    """
    out: list[Question] = []
    covered: set[str] = set()
    for card in waiting:
        if card.side != "theory" or card.full in covered:
            continue
        pool = [i for i in items[card.chapter] if i.kind == "check" and i.options and card.objective in i.objectives]
        chosen = min(pool, key=lambda i: ((card.chapter, i.id) not in missed, last.get((card.chapter, i.id), "")))
        covered.update(f"{card.chapter}.{o}" for o in chosen.objectives)
        out.append(Question(card.chapter, chosen, card))
    return out


def mix(asked: Sequence[Question]) -> list[Question]:
    """The same questions with the chapters alternating where possible, so the topic does not give the answer away."""
    rest, out = list(asked), list[Question]()
    while rest:
        k = next((k for k, q in enumerate(rest) if not out or q.chapter != out[-1].chapter), 0)
        out.append(rest.pop(k))
    return out


@dataclass(frozen=True)
class Rebuild:
    """A solved exercise, to be written again."""

    chapter: str
    item: Item
    last: str  # when it was last solved or rewritten
    times: int  # how many times it was rewritten

    @property
    def day(self) -> date:
        return local_day(self.last)

    @property
    def due(self) -> date:
        return self.day + timedelta(days=REBUILD_DAYS[1 if self.times else 0])


def rebuilds(chapter: str, items: Sequence[Item], events: Iterable[dict[str, Any]]) -> list[Rebuild]:
    """The solved exercises and exams of a chapter. Short tries, the growing programs
    and the work in the learner's own folder are not among them."""
    tasks = {i.id: i for i in items if i.kind in TASKS and i.checked and not i.folder}
    out: dict[str, Rebuild] = {}
    for e in events:
        iid, kind = e["item"], e["kind"]
        if iid not in tasks or kind not in ("check", "rebuild") or not e["payload"].get("passed"):
            continue
        before = out[iid].times if iid in out else 0
        out[iid] = Rebuild(chapter, tasks[iid], e["ts"], before + (kind == "rebuild"))
    return list(out.values())


def to_rebuild(solved: Iterable[Rebuild], today: date) -> Rebuild | None:
    """The one that has waited longest; at most one is rewritten in a day."""
    known = list(solved)
    if any(r.times and r.day == today for r in known):
        return None
    return min((r for r in known if r.due <= today), key=lambda r: (r.last, r.chapter, r.item.id), default=None)
