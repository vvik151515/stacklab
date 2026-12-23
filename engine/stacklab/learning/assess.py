"""Comprehension measurement (ADR 0011): mastery per objective, a summary per section, pre- and post-tests.

Everything here is a plain function of the chapter's AST and the learner's
events, so each number shown to the learner can be recomputed and explained.

**Evidence.** An item counts at most once per phase:

- a check question: the first answer in the pre-test, the first answer while
  reading, and the first answer in the post-test (later answers come after the
  feedback, so they show what was read, not what was known);
- a check question in a spaced review: once a day, because days have passed
  since the feedback (ADR 0019);
- a prediction: its first answer;
- an exercise or exam with an automatic check: one observation, made when the
  outcome is settled. It is correct if the check passed before the solution
  was revealed. It is wrong if the solution was revealed first, or if the
  check failed and never passed. Tasks without a check are not measured, and
  neither are the short tries (``ladder=try``): their explanation is right
  above them, so they are for learning (ADR 0022).

The post-test repeats questions whose explanation the learner has already
read. It is compared with the pre-test, and does not enter the estimates
(ADR 0021).

Check questions and predictions are *theory* evidence, exercises are
*practice* evidence, and the two are estimated separately. A situation the
learner has not met before (ADR 0017) is *transfer* evidence, a third
estimate. Another variant of a situation already met is practice. A situation
counts like an exercise, once its outcome is settled. An objective that has
situations is *mastered* only when one of them was solved at first sight:
the other two sides alone cannot show that the knowledge can be used
elsewhere (ADR 0021). A failure at first sight can be made up for: days after
the solution was shown, the same situation with new data counts as transfer
again, so no mistake closes the way to mastery (ADR 0024).

Some objectives promise a way of working: a clean Git history, a handover, a
bug log. A single function cannot show that, so an objective marked
``own_work: true`` is mastered only with a task that was done in the learner's
own folder and passed its checks (ADR 0030). A guided task does not count,
because the steps are given there. After the solution was shown, the work has
to be made again: the same folder with the same content, checked once more
days later, shows nothing new.

Telling what a program prints is not writing one. An objective that promises
both is marked ``writes: true``, and is mastered only with a program the
learner wrote without help: a task that is not guided, or a situation that
asks for a program (ADR 0036).

**Lasting knowledge.** What works today may only be fresh in memory. So the
first situation solved without help starts a clock: after ``LASTING_DAYS`` the
objective is worth another one, if there is one, with a different story
(ADR 0031). The latest outcome after that day decides. If it was a failure,
the next success counts ``REPAIR_DAYS`` later, because an hour after the
solution it shows what was just read. All this is shown apart from *mastered*,
because nothing has gone wrong while the days pass.

**Model.** Bayesian Knowledge Tracing (Corbett and Anderson, 1995) per
objective, with fixed, documented parameters. An item linked to several
objectives is evidence for each of them.
"""

from __future__ import annotations

import json
import re
import unicodedata
from collections.abc import Collection, Mapping, Sequence
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from typing import Any

P_INIT = 0.2  # before any evidence: probably not known yet
P_LEARN = 0.15  # chance of learning it between two opportunities
P_SLIP = 0.1  # knows it, still answers wrong
GUESS_FLOOR = 0.05  # a free answer (prediction, program) is hard to guess

MASTERED = 0.85
LEVELS = (("mastered", MASTERED), ("progressing", 0.5), ("weak", 0.0))
PHASES = ("pre", "learn", "post")
SIDES = ("theory", "practice", "transfer")
TASKS = ("exercise", "exam", "project")
LASTING_DAYS = 14  # a success this long after the first one shows that the knowledge stayed (ADR 0031)
REPAIR_DAYS = 3  # wait after seeing the solution before a new try can make up for a failure (ADR 0024)


@dataclass(frozen=True)
class Item:
    id: str
    kind: str  # check | prediction | exercise | exam | project
    objectives: tuple[str, ...]
    options: tuple[bool, ...] = ()  # check questions: which options are right
    section: str | None = None
    target: str | None = None  # predictions: the example they belong to
    checked: bool = False  # exercises and exams: an automatic check decides the outcome; never a short try
    folder: bool = False  # done in the learner's own folder, outside the app (ADR 0029)
    guided: bool = False  # the steps are given

    @property
    def guess(self) -> float:
        """Chance of a right answer without knowing: one in the number of options for a single-answer question."""
        if self.kind == "check" and self.options:
            right = sum(self.options)
            return (
                max(GUESS_FLOOR, 1 / len(self.options)) if right == 1 else max(GUESS_FLOOR, 1 / 2 ** len(self.options))
            )
        return GUESS_FLOOR


def local_day(ts: str) -> date:
    """The learner's calendar day of a stored UTC time stamp."""
    return datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone().date()


def text_of(n: dict[str, Any]) -> str:
    """The plain text of a node, without marks."""
    if n.get("type") in ("text", "inline_code", "term"):
        return str(n.get("text") or "")
    if n.get("type") == "softbreak":
        return " "
    return "".join(text_of(c) for c in n.get("children", []))


def slug(s: str) -> str:
    """The section anchor, exactly as the reader makes it (``web/src/chapter.tsx``)."""
    s = "".join(c for c in unicodedata.normalize("NFD", s) if not 0x300 <= ord(c) <= 0x36F).lower()
    return re.sub(r"^-|-$", "", re.sub(r"[^a-z0-9]+", "-", s))[:60]


def _params(n: dict[str, Any]) -> dict[str, str]:
    return dict(n.get("attrs", {}).get("params", {}))


def _options(n: dict[str, Any]) -> tuple[bool, ...]:
    lists = [c for c in n.get("children", []) if c.get("type") == "bullet_list"]
    if not lists:
        return ()
    out = []
    for li in lists[0].get("children", []):
        m = re.match(r"^\[( |x|X)\]", text_of(li).lstrip())
        out.append(bool(m and m.group(1) != " "))
    return tuple(out)


def items(body: dict[str, Any]) -> list[Item]:
    """The measured items of a chapter, in reading order, with the h2 section each one is in."""
    out: list[Item] = []
    section: list[str | None] = [None]

    def walk(n: dict[str, Any]) -> None:
        if n.get("type") == "heading" and n.get("attrs", {}).get("level") == 2:
            section[0] = slug(text_of(n))
        if n.get("type") == "directive":
            name = n.get("attrs", {}).get("name")
            p = _params(n)
            # a project is measured when it names its objectives; the others are for building
            measured = name in ("check", "prediction", "exercise", "exam") or (name == "project" and p.get("objective"))
            if measured and p.get("id"):
                out.append(
                    Item(
                        id=p["id"],
                        kind=str(name),
                        objectives=tuple(p.get("objective", "").split()),
                        options=_options(n) if name == "check" else (),
                        section=section[0],
                        target=p.get("for"),
                        checked=bool(p.get("check")) and p.get("ladder") != "try",
                        folder=p.get("place") == "folder",
                        guided=p.get("ladder") == "guided",
                    )
                )
                return
        for c in n.get("children", []):
            walk(c)

    walk(body)
    return out


def sections(body: dict[str, Any]) -> list[dict[str, Any]]:
    """The h2 sections with the ids of the code examples and predictions they hold."""
    out: list[dict[str, Any]] = []
    for n in body.get("children", []):
        if n.get("type") == "heading" and n.get("attrs", {}).get("level") == 2:
            title = text_of(n)
            out.append({"id": slug(title), "title": title, "examples": [], "predictions": []})
        elif out:
            for d in _walk(n):
                if d.get("type") == "code" and _params(d).get("id") and d.get("attrs", {}).get("lang") == "python":
                    out[-1]["examples"].append(_params(d)["id"])
                if d.get("type") == "directive" and d.get("attrs", {}).get("name") == "prediction":
                    out[-1]["predictions"].append(_params(d).get("id") or f"pred-{_params(d).get('for')}")
    return out


def _walk(n: dict[str, Any]) -> list[dict[str, Any]]:
    return [n, *(d for c in n.get("children", []) for d in _walk(c))]


def grade(item: Item, choice: list[int]) -> bool:
    return bool(item.options) and all(right == (k in choice) for k, right in enumerate(item.options))


@dataclass(frozen=True)
class Settled:
    """The outcome of a situation, as evidence for its objectives ("P2.o3")."""

    situation: str
    objectives: tuple[str, ...]
    correct: bool
    new: bool  # the learner had not met this situation before
    ts: str
    repair: bool = False  # it had failed, and days later the learner got it with new data
    reads: bool = False  # the learner told what a program prints, and wrote none


# --- evidence and the model -----------------------------------------------------------


@dataclass(frozen=True)
class Observation:
    item: str
    correct: bool
    phase: str
    ts: str
    guessed: bool = False  # the learner marked the answer as a guess


def observations(events: list[dict[str, Any]], measured: list[Item]) -> dict[str, list[Observation]]:
    """Per item, the observations that count (see the module docstring), in time order."""
    by_id = {i.id: i for i in measured}
    seen: set[tuple[str, str]] = set()
    out: dict[str, list[Observation]] = {}
    exercise: dict[str, dict[str, Any]] = {}
    for e in events:
        iid, kind, data = e["item"], e["kind"], e["payload"]
        item = by_id.get(iid)
        if item is None:
            continue
        if item.kind in ("check", "prediction") and kind in ("answer", "pretest", "posttest", "review"):
            phase = {"pretest": "pre", "posttest": "post", "review": "review"}.get(kind, "learn")
            once = f"{phase} {e['ts'][:10]}" if phase == "review" else phase
            if (iid, once) in seen or (item.kind == "prediction" and (iid, "learn") in seen):
                continue
            seen.add((iid, once))
            guessed = data.get("confidence") == "tipp"
            out.setdefault(iid, []).append(Observation(iid, bool(data.get("correct")), phase, e["ts"], guessed))
        elif item.kind in TASKS and item.checked:
            st = exercise.setdefault(iid, {"done": False, "failed": False})
            if st["done"]:
                continue
            if kind == "reveal":
                st.update(done=True)
                out.setdefault(iid, []).append(Observation(iid, False, "learn", e["ts"]))
            elif kind == "check" and data.get("passed"):
                st.update(done=True)
                out.setdefault(iid, []).append(Observation(iid, True, "learn", e["ts"]))
            elif kind == "check":
                st["failed"], st["ts"] = True, e["ts"]
    for iid, st in exercise.items():
        if not st["done"] and st["failed"]:
            out.setdefault(iid, []).append(Observation(iid, False, "learn", st["ts"]))
    return out


def own_work(events: list[dict[str, Any]], measured: list[Item]) -> set[str]:
    """The tasks the learner did alone in a folder of their own: passed before the solution was shown, or made again
    days after. ``work`` marks the folder and its content (``lab.folder.mark``)."""
    folder = {i.id for i in measured if i.checked and i.folder and not i.guided}
    shown: dict[str, date] = {}
    known: set[tuple[str, str]] = set()  # passed with the solution at hand
    done: set[str] = set()
    for e in events:
        if e["item"] not in folder:
            continue
        day = local_day(e["ts"])
        if e["kind"] == "reveal":
            shown[e["item"]] = day
        elif e["kind"] == "check" and e["payload"].get("passed"):
            seen, work = shown.get(e["item"]), e["payload"].get("work")
            if seen is None or ((day - seen).days >= REPAIR_DAYS and (e["item"], work) not in known):
                done.add(e["item"])
            elif work:
                known.add((e["item"], work))
    return done


def lasting(settled: Sequence[Settled], objective: str) -> dict[str, Any] | None:
    """Did the knowledge stay? ``None`` until a situation was solved without help; then the day of the first
    success, whether a later one confirmed it, and the day from which the next try counts."""
    mine = sorted((s for s in settled if objective in s.objectives), key=lambda s: s.ts)
    first = next((local_day(s.ts) for s in mine if s.correct and (s.new or s.repair)), None)
    if first is None:
        return None
    done, due = False, first + timedelta(days=LASTING_DAYS)
    for s in mine:
        day = local_day(s.ts)
        if not s.correct:
            done, due = False, max(due, day + timedelta(days=REPAIR_DAYS))
        elif day >= due:
            done = True
    return {"since": first.isoformat(), "done": done, "due": None if done else due.isoformat()}


def bkt(evidence: list[tuple[bool, float]], p_init: float = P_INIT) -> float:
    """Probability that the skill is known after the observations; each is ``(correct, guess)``."""
    p = p_init
    for correct, guess in evidence:
        if correct:
            post = p * (1 - P_SLIP) / (p * (1 - P_SLIP) + (1 - p) * guess)
        else:
            post = p * P_SLIP / (p * P_SLIP + (1 - p) * (1 - guess))
        p = post + (1 - post) * P_LEARN
    return p


def level(p: float, n: int) -> str:
    if n == 0:
        return "no-evidence"
    return next(name for name, low in LEVELS if p >= low)


def _side(ev: list[tuple[bool, float]], covering: set[str]) -> dict[str, Any]:
    p = bkt(ev)
    return {
        "p": round(p, 3),
        "n": len(ev),
        "right": sum(1 for c, _ in ev if c),
        "level": level(p, len(ev)),
        "items": sorted(covering),
    }


def mastery(
    meta: dict[str, Any],
    measured: list[Item],
    obs: dict[str, list[Observation]],
    settled: Sequence[Settled] = (),
    covered: Mapping[str, set[str]] | None = None,
    own: Collection[str] = (),
) -> list[dict[str, Any]]:
    """Per objective, one estimate for each of ``SIDES``.

    ``settled`` are the outcomes of situations, ``covered`` the situations
    that exist for each objective, both by full id (``P2.o3``). ``own`` are the
    tasks done in the learner's own folder (``own_work``).
    """
    by_id = {i.id: i for i in measured}
    timeline = sorted((o for os in obs.values() for o in os if o.phase != "post"), key=lambda o: o.ts)
    measured = [i for i in measured if i.kind not in TASKS or i.checked]
    out = []
    for o in meta.get("objectives") or []:
        oid = str(o.get("id"))
        row: dict[str, Any] = {"id": oid, "text": o.get("text", "")}
        full = f"{meta.get('id')}.{oid}"
        for side, kinds in (("theory", ("check", "prediction")), ("practice", TASKS)):
            timed = [
                (ob.ts, ob.correct, by_id[ob.item].guess)
                for ob in timeline
                if by_id[ob.item].kind in kinds and oid in by_id[ob.item].objectives
            ]
            if side == "practice":
                timed += [(s.ts, s.correct, GUESS_FLOOR) for s in settled if full in s.objectives and not s.new]
            ev = [(correct, guess) for _, correct, guess in sorted(timed, key=lambda x: x[0])]
            row[side] = _side(ev, {i.id for i in measured if i.kind in kinds and oid in i.objectives})
        unaided = sorted((s for s in settled if full in s.objectives and (s.new or s.repair)), key=lambda s: s.ts)
        row["transfer"] = _side([(s.correct, GUESS_FLOOR) for s in unaided], (covered or {}).get(full, set()))
        tasks = [i.id for i in measured if i.folder and not i.guided and oid in i.objectives]
        row["own_work"] = {"items": tasks, "done": bool(set(tasks) & set(own))} if o.get("own_work") else None
        row["writing"] = {"done": _wrote(oid, full, timeline, by_id, settled)} if o.get("writes") else None
        row["lasting"] = lasting(settled, full)
        row["missing"] = _missing(row)
        row["status"] = {(): "mastered", ("situation",): "needs-situation"}.get(tuple(row["missing"]), "open")
        out.append(row)
    return out


def _wrote(
    oid: str, full: str, timeline: list[Observation], by_id: dict[str, Item], settled: Sequence[Settled]
) -> bool:
    """Did the learner write a working program for the objective without help?"""
    tasks = (by_id[ob.item] for ob in timeline if ob.correct)
    return any(i.kind in TASKS and not i.guided and oid in i.objectives for i in tasks) or any(
        s.correct and not s.reads and full in s.objectives for s in settled
    )


def _missing(row: dict[str, Any]) -> list[str]:
    """What the learner still has to show: ``theory``, ``practice``, ``situation`` (an unseen one),
    ``repair``, ``writing`` or ``own-work``."""
    theory, practice, transfer = (row[s] for s in SIDES)
    out = []
    if theory["items"] and theory["level"] != "mastered":
        out.append("theory")
    if practice["level"] == "weak" or (not theory["items"] and practice["level"] != "mastered"):
        out.append("practice")
    if transfer["level"] == "weak":
        out.append("repair")
    elif transfer["items"] and not transfer["right"]:
        out.append("situation")
    if row["writing"] and not row["writing"]["done"]:
        out.append("writing")
    if row["own_work"] and not row["own_work"]["done"]:
        out.append("own-work")
    return out


# --- tests and sections ----------------------------------------------------------------


def test_items(measured: list[Item]) -> list[Item]:
    """The pre- and post-test use the chapter's check questions, so the two scores compare like with like."""
    return [i for i in measured if i.kind == "check" and i.options]


def tests(events: list[dict[str, Any]], measured: list[Item]) -> dict[str, Any]:
    order = [i.id for i in test_items(measured)]  # reading order
    pool = set(order)
    # the learner may skip the pre-test; the reader then stops offering it
    out: dict[str, Any] = {"items": order, "skipped": any(e["kind"] == "skip" for e in events)}
    for phase, kind in (("pre", "pretest"), ("post", "posttest")):
        first: dict[str, bool] = {}
        last_ts = None
        for e in events:
            if e["kind"] == kind and e["item"] in pool and e["item"] not in first:
                first[e["item"]] = bool(e["payload"].get("correct"))
                last_ts = e["ts"]
        out[phase] = (
            {"done": len(first) == len(pool), "answered": len(first), "right": sum(first.values()), "ts": last_ts}
            if first
            else None
        )
    pre, post = out["pre"], out["post"]
    if pre and post and pre["done"] and post["done"] and pool:
        a, b = pre["right"] / len(pool), post["right"] / len(pool)
        out["gain"] = {
            "pre": round(a, 3),
            "post": round(b, 3),
            "normalized": round((b - a) / (1 - a), 3) if a < 1 else None,
        }
    return out


def section_summary(
    body: dict[str, Any], events: list[dict[str, Any]], feedback: dict[str, dict[str, Any]]
) -> list[dict[str, Any]]:
    """Per section: examples tried, predictions right on the first go, and the learner's own rating."""
    ran = {e["item"] for e in events if e["kind"] == "run"}
    first: dict[str, bool] = {}
    for e in events:
        if e["kind"] == "answer" and e["payload"].get("kind") == "prediction":
            first.setdefault(e["item"], bool(e["payload"].get("correct")))
    out = []
    for s in sections(body):
        fb = feedback.get(s["id"]) or {}
        out.append(
            {
                "id": s["id"],
                "title": s["title"],
                "examples": len(s["examples"]),
                "tried": sum(1 for x in s["examples"] if x in ran),
                "predictions": len(s["predictions"]),
                "predicted_right": sum(1 for p in s["predictions"] if first.get(p)),
                "clarity": fb.get("clarity"),
                "difficulty": fb.get("difficulty"),
            }
        )
    return out


def assessment(
    chapter: dict[str, Any],
    events: list[dict[str, Any]],
    feedback: dict[str, dict[str, Any]],
    settled: Sequence[Settled] = (),
    covered: Mapping[str, set[str]] | None = None,
) -> dict[str, Any]:
    measured = items(chapter["body"])
    obs = observations(events, measured)
    return {
        "objectives": mastery(
            {**chapter.get("meta", {}), "id": chapter.get("id")},
            measured,
            obs,
            settled,
            covered,
            own_work(events, measured),
        ),
        "sections": section_summary(chapter["body"], events, feedback),
        "tests": tests(events, measured),
        "model": {
            "p_init": P_INIT,
            "p_learn": P_LEARN,
            "p_slip": P_SLIP,
            "mastered": MASTERED,
            "lasting_days": LASTING_DAYS,
        },
    }


def knowledge(chapters: list[dict[str, Any]]) -> dict[str, Any]:
    """The learner's level across chapters, from the ``assessment`` of each one."""
    rows = []
    for c in chapters:
        objectives = c["assessment"]["objectives"]
        sides = [o[s] for o in objectives for s in SIDES if o[s]["items"]]
        measured = [s for s in sides if s["n"]]
        rows.append(
            {
                "id": c["id"],
                "number": c["number"],
                "hu": c["hu"],
                "objectives": len(objectives),
                "sides": len(sides),
                "measured": len(measured),
                "mastered": sum(1 for s in measured if s["level"] == "mastered"),
                "lasting": sum(1 for o in objectives if o["lasting"] and o["lasting"]["done"]),
                "weak": [o["text"] for o in objectives if any(o[s]["n"] and o[s]["level"] == "weak" for s in SIDES)],
            }
        )
    return {
        "chapters": rows,
        "sides": sum(r["sides"] for r in rows),
        "measured": sum(r["measured"] for r in rows),
        "mastered": sum(r["mastered"] for r in rows),
        "lasting": sum(r["lasting"] for r in rows),
    }


def parse_events(rows: list[Any]) -> list[dict[str, Any]]:
    return [{"item": r["item"], "kind": r["kind"], "payload": json.loads(r["payload"]), "ts": r["ts"]} for r in rows]
