"""One learner's measurement across chapters: levels, new situations, and what to do next."""

from __future__ import annotations

import secrets
from datetime import date, timedelta
from typing import Any

from stacklab.learning import advice, assess, challenges, mistakes, recall, situations
from stacklab.server.content import Library
from stacklab.storage.store import Store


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
        self.challenges = challenges.find(library.config.pack_roots)
        self.records = [
            r for r in challenges.records(self._events(challenges.PREFIX)) if r.attempt.situation in self.challenges
        ]
        self._chapters: dict[str, dict[str, Any]] = {}

    def _events(self, prefix: str) -> list[dict[str, Any]]:
        rows = self.store.events_like(f"{prefix}:")
        return [{"chapter": r["chapter"], **e} for r, e in zip(rows, assess.parse_events(rows), strict=True)]

    def _situation_events(self) -> tuple[list[str], list[dict[str, Any]]]:
        rows = self.store.events_like(f"{situations.PREFIX}:")
        return [r["chapter"] for r in rows], assess.parse_events(rows)

    # --- levels --------------------------------------------------------------------

    def settled(self) -> list[assess.Settled]:
        return [
            assess.Settled(
                a.situation,
                self.known[a.situation].objectives,
                a.outcome == "solved",
                a.new,
                a.ts,
                a.repair,
                self.known[a.situation].reads,
            )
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
            data = self.library.text(cid)
            if data is None:
                return None
            events = assess.parse_events(self.store.events(cid))
            feedback = {f["section"]: f for f in self.store.feedback(cid)}
            items = assess.items(data["body"])
            assessment = assess.assessment(data, events, feedback, self.settled(), self.covered())
            for o in assessment["objectives"]:
                o["repair_from"] = self._repair_from(f"{cid}.{o['id']}") if "repair" in o["missing"] else None
            self._chapters[cid] = {
                "hu": data["hu"],
                "body": data["body"],
                "items": items,
                "events": events,
                "observations": assess.observations(events, items),
                "assessment": assessment,
            }
        return self._chapters[cid]

    def _repair_from(self, objective: str) -> str | None:
        """The first day when a situation of the objective, met before, can make up for a failure."""
        last = {a.situation: a.ts for a in self.attempts if a.outcome != "open"}
        days = [
            recall.local_day(ts) + timedelta(days=situations.REPAIR_DAYS)
            for sid, ts in last.items()
            if sid in self.known and objective in self.known[sid].objectives
        ]
        return min(days).isoformat() if days else None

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

    def _waiting(self, states: list[advice.ChapterState], today: date | None = None) -> tuple[set[str], set[str]]:
        """Objectives solved without help and not confirmed later: those still resting, and those worth another try."""
        now = (today or date.today()).isoformat()
        rows = {f"{c.id}.{o['id']}": o["lasting"] for c in states for o in c.objectives}
        open_ = {o: str(r["due"]) for o, r in rows.items() if r and not r["done"]}
        return {o for o, due in open_.items() if due > now}, {o for o, due in open_.items() if due <= now}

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
            self.review(states)["advise"],
            self._challenge_step(states),
            len(self._waiting(states)[1]),
        )
        return {
            "steps": steps,
            "fresh": len(fresh),
            "ready": len(pool),
            "total": len(self.known),
            "open": self._row(unfinished) if unfinished else None,
            "attempts": [self._row(a) for a in reversed(self.attempts) if a.situation in self.known],
        }

    # --- challenges ------------------------------------------------------------------

    def open_challenges(self, states: list[advice.ChapterState]) -> list[situations.Situation]:
        """The challenges whose every chapter has been practised."""
        practised = {c.id for c in states if c.practised}
        return [c for c in self.challenges.values() if challenges.chapters(c) <= practised]

    def _challenge_step(self, states: list[advice.ChapterState]) -> str | None:
        """``open``: one was begun. ``new``: an unseen one is waiting."""
        if any(r.result == "open" for r in self.records):
            return "open"
        met = {r.attempt.situation for r in self.records}
        return "new" if any(c.id not in met for c in self.open_challenges(states)) else None

    def _challenge_row(self, r: challenges.Record) -> dict[str, Any]:
        a = r.attempt
        return {
            "challenge": a.situation,
            "seed": a.seed,
            "title": self.challenges[a.situation].title,
            "new": a.new,
            "tries": a.tries,
            "hints": r.hints,
            "result": r.result,
            "ts": a.ts,
        }

    def challenge_overview(self) -> dict[str, Any]:
        states = self.states()
        ready = self.open_challenges(states)
        met = {r.attempt.situation for r in self.records}
        practised = {c.id for c in states if c.practised}
        locked = [challenges.chapters(c) - practised for c in self.challenges.values() if c not in ready]
        # the nearest one: the fewest chapters still to practise, the earliest first
        missing = (sorted(n for c in m if (n := self.reg.number(c))) for m in locked)
        nearest = min(missing, key=lambda n: (len(n), n), default=[])
        first = [r for r in self.records if r.attempt.new and r.result != "open"]
        unfinished = next((r for r in reversed(self.records) if r.result == "open"), None)
        return {
            "ready": len(ready),
            "fresh": sum(1 for c in ready if c.id not in met),
            "total": len(self.challenges),
            "needs": nearest,
            "open": self._challenge_row(unfinished) if unfinished else None,
            "first": {k: sum(1 for r in first if r.result == k) for k in ("alone", "helped", "revealed")},
            "attempts": [self._challenge_row(r) for r in reversed(self.records)],
        }

    def draw_challenge(self) -> dict[str, Any] | None:
        """The unfinished challenge, an unseen one, or the one met longest ago with new data."""
        unfinished = next((r.attempt for r in reversed(self.records) if r.result == "open"), None)
        if unfinished:
            return {"challenge": unfinished.situation, "seed": unfinished.seed}
        done = [r.attempt for r in self.records]
        chosen = situations.choose(self.open_challenges(self.states()), done, {}, tuple(self.reg.path))
        if chosen is None:
            return None
        used = {a.seed for a in done if a.situation == chosen.id}
        seed = secrets.randbelow(situations.MAX_SEED)
        while seed in used:
            seed = secrets.randbelow(situations.MAX_SEED)
        self.store.add_event(chosen.chapter, challenges.item_id(chosen.id, seed), "start", {})
        return {"challenge": chosen.id, "seed": seed}

    def record(self, cid: str, seed: int) -> challenges.Record | None:
        return next((r for r in self.records if (r.attempt.situation, r.attempt.seed) == (cid, seed)), None)

    def challenge_view(self, r: challenges.Record) -> dict[str, Any]:
        """The task and the learner's work on it; the solution only once the outcome is settled."""
        c, seed = self.challenges[r.attempt.situation], r.attempt.seed
        item = challenges.item_id(c.id, seed)
        code = self.store.progress(c.chapter)["code"]
        return {
            **challenges.public(c, seed, r.hints),
            **self._challenge_row(r),
            "code": code.get(item),
            "plan": code.get(f"terv-{item}"),
            "trials": [{"stdin": t.stdin, "expected": t.expected, "verdict": t.verdict} for t in r.trials],
            "min_trials": challenges.MIN_TRIALS,
            "review": challenges.review(c, seed, code.get(item) or "", r.trials) if r.result != "open" else None,
        }

    # --- spaced review -----------------------------------------------------------------

    def _cards(self, states: list[advice.ChapterState]) -> list[recall.Card]:
        """The review cards of the practised chapters."""
        outcomes: dict[str, list[recall.Answer]] = {o: [] for s in self.pool(states) for o in s.objectives}
        for s in self.settled():
            for o in s.objectives:
                outcomes.setdefault(o, []).append(recall.Answer(recall.local_day(s.ts), s.correct))
        out = []
        for st in states:
            c = self.chapter(st.id)
            if c is None or not st.practised:
                continue
            mine = {o.partition(".")[2]: a for o, a in outcomes.items() if o.partition(".")[0] == st.id}
            out.extend(recall.cards(st.id, c["items"], c["observations"], mine))
        return out

    def review(self, states: list[advice.ChapterState] | None = None, today: date | None = None) -> dict[str, Any]:
        """Today's review: the questions, one programming task, and what comes later."""
        states, today = states or self.states(), today or date.today()
        chapters = {st.id: st for st in states}
        texts = {f"{st.id}.{o['id']}": str(o["text"]) for st in states for o in st.objectives}
        cards = self._cards(states)
        waiting = recall.due(cards, today)
        items = {cid: (self.chapter(cid) or {"items": []})["items"] for cid in chapters}
        last: dict[tuple[str, str], str] = {}
        missed: set[tuple[str, str]] = set()
        reviewed = 0
        for cid in chapters:
            for os in (self.chapter(cid) or {"observations": {}})["observations"].values():
                last.update({(cid, o.item): o.ts for o in os})
                missed.update((cid, o.item) for o in os[-1:] if not o.correct and o.phase != "pre")
                reviewed += sum(1 for o in os if o.phase == "review" and recall.local_day(o.ts) == today)
        found = recall.questions(waiting, items, last, missed)
        lessons = {(m.chapter, m.item): m.lesson for m in self.mistakes() if m.lesson}
        practice = next((c for c in waiting if c.side == "practice"), None)
        rebuild = recall.to_rebuild(
            (r for cid in chapters if (c := self.chapter(cid)) for r in recall.rebuilds(cid, c["items"], c["events"])),
            today,
        )
        later = sorted(c.due for c in cards if c.due > today)

        def about(c: recall.Card) -> dict[str, Any]:
            st = chapters[c.chapter]
            return {"chapter": c.chapter, "number": st.number, "objective": c.full, "text": texts.get(c.full, "")}

        return {
            "questions": [
                {
                    **about(q.card),
                    "item": q.item.id,
                    "section": q.item.section,
                    "box": q.card.box,
                    "missed": (q.chapter, q.item.id) in missed,
                    "lesson": lessons.get((q.chapter, q.item.id), ""),
                }
                for q in recall.mix(found[: recall.SESSION])
            ],
            "waiting": len(found),
            "practice": about(practice) if practice else None,
            "rebuild": self._rebuild_row(rebuild, chapters[rebuild.chapter].number, today) if rebuild else None,
            "open": self._row(unfinished) if (unfinished := self.open_attempt()) else None,
            "reviewed": reviewed,
            "next": later[0].isoformat() if later else None,
            "boxes": [sum(1 for c in cards if c.box == k + 1) for k in range(len(recall.INTERVALS))],
            "intervals": list(recall.INTERVALS),
            # a full sitting is enough for a day: the rest stays due, but is no longer recommended
            "advise": 0 if reviewed >= recall.SESSION else len(found) + bool(practice) + bool(rebuild),
        }

    def _rebuild_row(self, r: recall.Rebuild, number: int | None, today: date) -> dict[str, Any]:
        """``draft``: a new version begun but not finished; a finished one is not offered as a start."""
        draft = self.store.saved(r.chapter, recall.REBUILD_PREFIX + r.item.id)
        return {
            "chapter": r.chapter,
            "number": number,
            "item": r.item.id,
            "section": r.item.section,
            "days": (today - r.day).days,
            "times": r.times,
            "draft": draft[0] if draft and draft[1] > r.last else None,
        }

    def solved(self, cid: str, iid: str) -> bool:
        c = self.chapter(cid)
        return c is not None and any(r.item.id == iid for r in recall.rebuilds(cid, c["items"], c["events"]))

    def answer_review(self, cid: str, iid: str, choice: list[int], confidence: str | None) -> dict[str, Any] | None:
        """Grade and record one review answer; ``None`` if this question cannot be reviewed."""
        c = self.chapter(cid)
        item = next((i for i in c["items"] if i.id == iid), None) if c else None
        practised = any(st.id == cid and st.practised for st in self.states())
        if item is None or item.kind != "check" or not item.options or not practised:
            return None
        correct = assess.grade(item, choice)

        def asked(coach: Coach) -> dict[str, recall.Card]:
            found = [k for k in coach._cards(coach.states()) if k.chapter == cid and k.side == "theory"]
            return {k.objective: k for k in found if k.objective in item.objectives}

        # a question on two objectives also starts the one never asked; the answer is about the one that came back
        before = asked(self)
        self.store.add_event(cid, iid, "review", {"choice": choice, "correct": correct, "confidence": confidence})
        after = asked(Coach(self.library, self.store))
        mine = [k for o, k in after.items() if o in before] or list(after.values())
        first = min(mine, key=lambda k: k.due) if mine else None
        return {
            "correct": correct,
            "due": first.due.isoformat() if first else None,
            "box": first.box if first else None,
        }

    # --- the learner's mistakes ----------------------------------------------------------

    def mistakes(self) -> list[mistakes.Mistake]:
        """Every mistake of the learner: the open ones first, those they were sure about before the rest (ADR 0024)."""
        chapters, events = self._situation_events()
        found = mistakes.in_situations(
            [{"chapter": c, **e} for c, e in zip(chapters, events, strict=True)],
            {s.id: (s.title, s.objectives) for s in self.known.values()},
        )
        solved = [(recall.local_day(s.ts), s.objectives) for s in self.settled() if s.correct]
        for cid in self.available:
            c = self.chapter(cid)
            if c is not None and c["events"]:
                found.extend(mistakes.in_chapter(cid, c["body"], c["items"], c["events"], solved))
        found.sort(key=lambda m: m.ts, reverse=True)
        return sorted(found, key=lambda m: (m.fixed is not None, not m.sure))

    def mistake_rows(self) -> dict[str, Any]:
        rows = [{**m.row(), "number": self.reg.number(m.chapter)} for m in self.mistakes()]
        reviewable = {st.id for st in self.states() if st.practised}
        for r in rows:
            r["reviewable"] = r["chapter"] in reviewable
        return {"rows": rows, "open": sum(1 for r in rows if not r["fixed"])}

    def add_lesson(self, chapter: str, item: str, text: str) -> bool:
        """Save the learner's own words about one of their mistakes; an empty text takes them back."""
        key = mistakes.key(item)
        if not any(m.chapter == chapter and mistakes.key(m.item) == key for m in self.mistakes()):
            return False
        self.store.add_event(chapter, item, "lesson", {"text": text.strip()})
        return True

    def draw(self, objective: str | None = None) -> dict[str, Any] | None:
        """The unfinished situation, or a new one; ``None`` if no chapter has been practised yet.

        With ``objective`` ("P2.o3"), one that practises it.
        """
        unfinished = self.open_attempt()
        if unfinished:
            return {"situation": unfinished.situation, "seed": unfinished.seed}
        states = self.states()
        sure = {f"{c.id}.{o['id']}": float(o["transfer"]["p"]) for c in states for o in c.objectives}
        pool = [s for s in self.pool(states) if objective is None or objective in s.objectives]
        if any(f"{c.id}.{o['id']}" == objective and "writing" in o["missing"] for c in states for o in c.objectives):
            pool = [s for s in pool if not s.reads] or pool
        chosen = situations.choose(pool, self.attempts, sure, tuple(self.reg.path), self._waiting(states)[0])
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
        out["lesson"] = next((m.lesson for m in self.mistakes() if mistakes.key(m.item) == mistakes.key(item)), None)
        out["solution"] = situations.solution(s, a.seed) if a.outcome != "open" else None
        return out
