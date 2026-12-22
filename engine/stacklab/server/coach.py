"""One learner's measurement across chapters: levels, new situations, and what to do next."""

from __future__ import annotations

import secrets
from typing import Any

from stacklab import advice, assess, situations
from stacklab.server.content import Library
from stacklab.store import Store


class Coach:
    def __init__(self, library: Library, store: Store) -> None:
        self.library, self.store = library, store
        self.reg = library.reg
        sources = library.sources()
        self.known = situations.find(library.config.pack_roots)
        self.available = [c for c in self.reg.path if c in sources]
        self.attempts = situations.attempts(
            [{"chapter": chapter, **e} for chapter, e in zip(*self._situation_events(), strict=True)]
        )
        self._chapters: dict[str, dict[str, Any]] = {}

    def _situation_events(self) -> tuple[list[str], list[dict[str, Any]]]:
        rows = self.store.events_like(f"{situations.PREFIX}:")
        return [r["chapter"] for r in rows], assess.parse_events(rows)

    # --- levels --------------------------------------------------------------------

    def settled(self) -> list[assess.Settled]:
        return [
            assess.Settled(a.situation, self.known[a.situation].objectives, a.outcome == "solved", a.new, a.ts)
            for a in self.attempts
            if a.outcome != "open" and a.situation in self.known
        ]

    def covered(self) -> dict[str, set[str]]:
        out: dict[str, set[str]] = {}
        for s in self.known.values():
            for o in s.objectives:
                out.setdefault(o, set()).add(s.id)
        return out

    def chapter(self, cid: str) -> dict[str, Any] | None:
        """The chapter's measured items, the learner's events and the assessment made of them."""
        if cid not in self._chapters:
            data = self.library.chapter(cid)
            if data is None:
                return None
            events = assess.parse_events(self.store.events(cid))
            feedback = {f["section"]: f for f in self.store.feedback(cid)}
            items = assess.items(data["body"])
            self._chapters[cid] = {
                "hu": data["registry"]["hu"],
                "items": items,
                "events": events,
                "observations": assess.observations(events, items),
                "assessment": assess.assessment(data, events, feedback, self.settled(), self.covered()),
            }
        return self._chapters[cid]

    def knowledge(self) -> dict[str, Any]:
        rows = []
        for cid in self.available:
            c = self.chapter(cid)
            if c is not None:
                rows.append({"id": cid, "number": self.reg.number(cid), "hu": c["hu"], "assessment": c["assessment"]})
        return assess.knowledge(rows)

    def states(self) -> list[advice.ChapterState]:
        """The chapters the learner can work on: those whose prerequisites can be opened, and any already begun."""
        out = []
        for cid in self.available:
            c = self.chapter(cid)
            if c is None:
                continue
            st = advice.state(cid, self.reg.number(cid), c["hu"], c, c["events"])
            if st.started or self.reg.ancestors(cid) <= set(self.available):
                out.append(st)
        return out

    # --- new situations --------------------------------------------------------------

    def pool(self, states: list[advice.ChapterState]) -> list[situations.Situation]:
        """The situations of the chapters the learner has practised."""
        practised = {c.id for c in states if c.practised}
        return [s for s in self.known.values() if s.chapter in practised]

    def open_attempt(self) -> situations.Attempt | None:
        return next((a for a in reversed(self.attempts) if a.outcome == "open" and a.situation in self.known), None)

    def _row(self, a: situations.Attempt) -> dict[str, Any]:
        s = self.known[a.situation]
        return {
            "situation": a.situation,
            "seed": a.seed,
            "title": s.title,
            "chapter": a.chapter,
            "number": self.reg.number(a.chapter),
            "new": a.new,
            "tries": a.tries,
            "outcome": a.outcome,
            "ts": a.ts,
        }

    def overview(self) -> dict[str, Any]:
        states = self.states()
        pool = self.pool(states)
        met = {a.situation for a in self.attempts}
        unfinished = self.open_attempt()
        fresh = [s for s in pool if s.id not in met]
        steps = advice.next_steps(
            states,
            self.reg.ancestors,
            {"title": self.known[unfinished.situation].title} if unfinished else None,
            len(fresh),
        )
        return {
            "steps": steps,
            "fresh": len(fresh),
            "ready": len(pool),
            "total": len(self.known),
            "open": self._row(unfinished) if unfinished else None,
            "attempts": [self._row(a) for a in reversed(self.attempts) if a.situation in self.known],
        }

    def draw(self) -> dict[str, Any] | None:
        """The unfinished situation, or a new one; ``None`` if no chapter has been practised yet."""
        unfinished = self.open_attempt()
        if unfinished:
            return {"situation": unfinished.situation, "seed": unfinished.seed}
        states = self.states()
        sure = {f"{c.id}.{o['id']}": float(o["transfer"]["p"]) for c in states for o in c.objectives}
        chosen = situations.choose(self.pool(states), self.attempts, sure, tuple(self.reg.path))
        if chosen is None:
            return None
        used = {a.seed for a in self.attempts if a.situation == chosen.id}
        seed = secrets.randbelow(situations.MAX_SEED)
        while seed in used:
            seed = secrets.randbelow(situations.MAX_SEED)
        self.store.add_event(chosen.chapter, situations.item_id(chosen.id, seed), "start", {})
        return {"situation": chosen.id, "seed": seed}

    def attempt(self, sid: str, seed: int) -> situations.Attempt | None:
        return next((a for a in self.attempts if (a.situation, a.seed) == (sid, seed) and sid in self.known), None)

    def view(self, a: situations.Attempt) -> dict[str, Any]:
        """The task as the learner sees it; the solution only once the outcome is settled."""
        s = self.known[a.situation]
        item = situations.item_id(a.situation, a.seed)
        out = {**situations.public(s, a.seed), **self._row(a), "code": self.store.progress(a.chapter)["code"].get(item)}
        out["solution"] = situations.solution(s, a.seed) if a.outcome != "open" else None
        return out
