"""The learner's mistakes: what went wrong, whether it has been put right, and their own words about it (ADR 0024).

Everything is computed from the event log. A mistake is put right by showing
the knowledge, not by reading the explanation:

- a check question: a right answer, not marked as a guess, on a later day;
- a prediction: the same, for any question of one of its objectives;
- an exercise: the check passes before the solution was shown; after that, a
  solved situation of one of its objectives on a later day;
- a situation: the program passes; after the solution was shown, another
  variant of it on a later day.

The pre-test asks what nobody has taught yet, and the short tries are for
practice, so neither of them is a mistake.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from dataclasses import asdict, dataclass, field
from datetime import date
from typing import Any

from stacklab.learning.assess import TASKS, Item, text_of
from stacklab.learning.recall import local_day

PREFIX = "helyzet"  # situations.PREFIX; that module is not needed for the rest
ANSWERS = ("answer", "posttest", "review")
LABEL_MAX = 240


@dataclass
class Mistake:
    chapter: str
    item: str
    kind: str  # check | prediction | exercise | exam | situation
    label: str  # the question, or the title of the task
    objectives: tuple[str, ...]  # full ids: "P2.o3"
    link: str
    ts: str = ""  # the last time it went wrong
    times: int = 0
    sure: bool = False  # the learner had been sure of a wrong answer
    what: list[str] = field(default_factory=list)  # the wrong answer, or the checks that failed
    shown: bool = False  # the learner has seen the solution
    fixed: str | None = None
    lesson: str = ""
    code: str = ""  # the program a question asks about

    def wrong(self, ts: str, what: Iterable[str]) -> None:
        self.ts, self.fixed = ts, None
        self.times += 1
        self.what = [w for w in what if w]

    def row(self) -> dict[str, Any]:
        return asdict(self)


def key(item: str) -> str:
    """A situation is one mistake whichever variant it was made in."""
    return item.rpartition(":")[0] if item.startswith(f"{PREFIX}:") else item


def _shorten(text: str) -> str:
    text = " ".join(text.split())
    return text if len(text) <= LABEL_MAX else text[: LABEL_MAX - 1].rstrip() + "…"


def _described(body: dict[str, Any]) -> dict[str, tuple[str, list[str], str]]:
    """Per question or task: its first paragraph, its options without the mark of the right one, and its program."""
    out: dict[str, tuple[str, list[str], str]] = {}

    def walk(n: dict[str, Any]) -> None:
        params = dict(n.get("attrs", {}).get("params", {})) if n.get("type") == "directive" else {}
        if params.get("id"):
            kids = n.get("children", [])
            label = next((text_of(c) for c in kids if c.get("type") == "paragraph"), "")
            lists = [c for c in kids if c.get("type") == "bullet_list"]
            options = [_option(li) for li in lists[0].get("children", [])] if lists else []
            code = next((str(c.get("text", "")).rstrip() for c in kids if c.get("type") == "code"), "")
            out[params["id"]] = (_shorten(label), options, code)
        for c in n.get("children", []):
            walk(c)

    walk(body)
    return out


def _option(li: dict[str, Any]) -> str:
    first = (li.get("children") or [{}])[0]
    own = []
    for c in first.get("children", []):
        if c.get("type") in ("softbreak", "hardbreak"):
            break  # the rest explains the option
        own.append(text_of(c))
    text = "".join(own).strip()
    return _shorten(text[3:] if text[:3] in ("[ ]", "[x]", "[X]") else text)


def in_chapter(
    cid: str,
    body: dict[str, Any],
    items: Sequence[Item],
    events: Sequence[dict[str, Any]],
    solved: Sequence[tuple[date, tuple[str, ...]]] = (),
) -> list[Mistake]:
    """The mistakes in the questions and tasks of a chapter. ``solved``: day and objectives of the solved situations."""
    log = _ChapterLog(cid, body)
    by_id = {i.id: i for i in items if i.kind not in TASKS or i.checked}
    for e in events:
        if item := by_id.get(e["item"]):
            log.read(item, e["kind"], e["payload"], e["ts"])
    return log.mistakes(solved)


class _ChapterLog:
    """Reads the events of a chapter in order, and keeps the mistakes found so far."""

    def __init__(self, cid: str, body: dict[str, Any]) -> None:
        self.cid = cid
        self.texts = _described(body)
        self.found: dict[str, Mistake] = {}
        self.recalled: list[tuple[str, tuple[str, ...]]] = []  # right answers after days, with their objectives
        self.lessons: dict[str, str] = {}

    def _objectives(self, item: Item) -> tuple[str, ...]:
        return tuple(f"{self.cid}.{o}" for o in item.objectives)

    def _at(self, item: Item) -> Mistake:
        if item.id not in self.found:
            anchors = {"check": f"kerdes-{item.id}", "prediction": item.section or ""}
            link = f"/olvaso/{self.cid}#{anchors.get(item.kind, f'feladat-{item.id}')}"
            label, _, code = self.texts.get(item.id, ("", [], ""))
            self.found[item.id] = Mistake(self.cid, item.id, item.kind, label, self._objectives(item), link, code=code)
        return self.found[item.id]

    def read(self, item: Item, kind: str, data: dict[str, Any], ts: str) -> None:
        if kind == "lesson":
            self.lessons[item.id] = str(data.get("text", ""))
        elif item.kind == "check" and kind in ANSWERS:
            self._answer(item, kind, data, ts)
        elif item.kind == "prediction" and kind == "answer":
            if item.id not in self.found and not data.get("correct"):
                self._at(item).wrong(ts, [_shorten(str(data.get("guess", "")))])
        elif item.kind in TASKS and kind == "check":
            self._checked(item, data, ts)
        elif item.kind in TASKS and kind == "reveal":
            m = self._at(item)
            if m.fixed is None:
                m.shown, m.ts = True, m.ts or ts

    def _answer(self, item: Item, kind: str, data: dict[str, Any], ts: str) -> None:
        if not data.get("correct"):
            m = self._at(item)
            options = self.texts.get(item.id, ("", [], ""))[1]
            m.wrong(ts, [options[k] for k in data.get("choice", []) if 0 <= k < len(options)])
            m.sure = m.sure or data.get("confidence") == "biztos"
        elif kind != "answer" and data.get("confidence") != "tipp":
            self.recalled.append((ts, self._objectives(item)))
            earlier = self.found.get(item.id)
            if earlier and earlier.fixed is None and local_day(ts) > local_day(earlier.ts):
                earlier.fixed = ts

    def _checked(self, item: Item, data: dict[str, Any], ts: str) -> None:
        earlier = self.found.get(item.id)
        if not data.get("passed"):
            if earlier is None or earlier.fixed is None:
                self._at(item).wrong(ts, data.get("failed", []))
        elif earlier and not earlier.shown and earlier.fixed is None:
            earlier.fixed = ts

    def mistakes(self, solved: Sequence[tuple[date, tuple[str, ...]]]) -> list[Mistake]:
        for m in self.found.values():
            m.lesson = self.lessons.get(m.item, "")
            if m.fixed is None and m.kind != "check":
                m.fixed = self._put_right_elsewhere(m, solved)
        return list(self.found.values())

    def _put_right_elsewhere(self, m: Mistake, solved: Sequence[tuple[date, tuple[str, ...]]]) -> str | None:
        """The same knowledge shown later: a question for a prediction, a new situation for a task."""
        since = local_day(m.ts)
        if m.kind == "prediction":
            return next((ts for ts, os in self.recalled if set(os) & set(m.objectives) and local_day(ts) > since), None)
        days = [day for day, os in solved if set(os) & set(m.objectives) and day > since]
        return min(days).isoformat() if days else None


def in_situations(events: Iterable[dict[str, Any]], known: Mapping[str, tuple[str, tuple[str, ...]]]) -> list[Mistake]:
    """The mistakes in new situations; one entry for each situation, whatever its data was."""
    found: dict[str, Mistake] = {}
    lessons: dict[str, str] = {}
    for e in events:
        parts = e["item"].split(":")
        if len(parts) != 3 or parts[1] not in known:
            continue
        sid, seed, ts = parts[1], parts[2], e["ts"]
        failed = e["kind"] == "check" and not e["payload"].get("passed")
        if e["kind"] == "lesson":
            lessons[sid] = str(e["payload"].get("text", ""))
        elif failed or e["kind"] == "reveal":
            title, objectives = known[sid]
            m = found.setdefault(sid, Mistake(e["chapter"], e["item"], "situation", title, objectives, ""))
            m.item, m.link = e["item"], f"/helyzetek/{sid}/{seed}"
            if failed:
                m.wrong(ts, e["payload"].get("failed", []))
            else:
                m.ts, m.shown, m.fixed = ts, True, None
        elif e["kind"] == "check" and sid in found:
            m = found[sid]
            if m.fixed is None and (not m.shown or local_day(ts) > local_day(m.ts)):
                m.fixed = ts
    for sid, m in found.items():
        m.lesson = lessons.get(sid, "")
    return list(found.values())
