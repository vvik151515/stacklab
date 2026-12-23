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
    by_id = {i.id: i for i in items if i.kind not in TASKS or i.checked}
    texts = _described(body)
    found: dict[str, Mistake] = {}
    recalled: list[tuple[str, tuple[str, ...]]] = []  # right answers after days, with their objectives
    lessons: dict[str, str] = {}

    def at(item: Item) -> Mistake:
        if item.id not in found:
            anchor = {"check": f"kerdes-{item.id}", "prediction": item.section or ""}.get(
                item.kind, f"feladat-{item.id}"
            )
            objectives = tuple(f"{cid}.{o}" for o in item.objectives)
            label, _, code = texts.get(item.id, ("", [], ""))
            found[item.id] = Mistake(cid, item.id, item.kind, label, objectives, f"/olvaso/{cid}#{anchor}", code=code)
        return found[item.id]

    for e in events:
        item, data, ts = by_id.get(e["item"]), e["payload"], e["ts"]
        if item is None:
            continue
        if e["kind"] == "lesson":
            lessons[item.id] = str(data.get("text", ""))
        elif item.kind == "check" and e["kind"] in ANSWERS:
            if not data.get("correct"):
                m = at(item)
                options = texts.get(item.id, ("", [], ""))[1]
                m.wrong(ts, [options[k] for k in data.get("choice", []) if 0 <= k < len(options)])
                m.sure = m.sure or data.get("confidence") == "biztos"
            elif e["kind"] != "answer" and data.get("confidence") != "tipp":
                recalled.append((ts, tuple(f"{cid}.{o}" for o in item.objectives)))
                m2 = found.get(item.id)
                if m2 and m2.fixed is None and local_day(ts) > local_day(m2.ts):
                    m2.fixed = ts
        elif item.kind == "prediction" and e["kind"] == "answer" and item.id not in found and not data.get("correct"):
            at(item).wrong(ts, [_shorten(str(data.get("guess", "")))])
        elif item.kind in TASKS and e["kind"] == "check":
            if not data.get("passed"):
                if item.id not in found or found[item.id].fixed is None:
                    at(item).wrong(ts, data.get("failed", []))
            elif item.id in found and not found[item.id].shown and found[item.id].fixed is None:
                found[item.id].fixed = ts
        elif item.kind in TASKS and e["kind"] == "reveal":
            m = at(item)
            if m.fixed is None:
                m.shown, m.ts = True, m.ts or ts

    for m in found.values():
        m.lesson = lessons.get(m.item, "")
        if m.fixed is not None or m.kind == "check":
            continue
        if m.kind == "prediction":
            m.fixed = next(
                (ts for ts, os in recalled if set(os) & set(m.objectives) and local_day(ts) > local_day(m.ts)), None
            )
        else:
            days = [d for d, os in solved if set(os) & set(m.objectives) and d > local_day(m.ts)]
            m.fixed = min(days).isoformat() if days else None
    return list(found.values())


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
