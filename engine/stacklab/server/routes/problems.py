"""Problems outside the chapters: new situations (ADR 0017) and challenges that combine chapters (ADR 0025).

A problem is drawn with a seed, so the address ``{id}/{seed}`` always means the
same numbers and names.
"""

from __future__ import annotations

from typing import Annotated, Any

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from stacklab.learning import challenges, situations
from stacklab.server.bodies import CodeIn
from stacklab.server.coach import Coach
from stacklab.server.context import Ctx, Learner, Me, there
from stacklab.storage.store import Store

router = APIRouter()


class TrialIn(BaseModel):
    stdin: str = Field(max_length=4000)
    expected: str = Field(min_length=1, max_length=4000)


# --- new situations ----------------------------------------------------------------


def _attempt(learner: Learner, sid: str, seed: int) -> situations.Attempt:
    return there(learner.attempt(sid, seed), "ezt a helyzetet még nem kaptad meg")


Attempt = Annotated[situations.Attempt, Depends(_attempt)]


@router.post("/api/situations/draw")
def situation_draw(learner: Learner, objective: str | None = None) -> dict[str, Any]:
    drawn = learner.draw(objective)
    if drawn is None:
        raise HTTPException(409, "előbb oldj meg legalább egy feladatot egy fejezetben")
    return drawn


@router.get("/api/situations/{sid}/{seed}")
def situation(learner: Learner, attempt: Attempt) -> dict[str, Any]:
    return learner.view(attempt)


@router.post("/api/situations/{sid}/{seed}/check")
def situation_check(learner: Learner, me: Me, attempt: Attempt, sid: str, seed: int, body: CodeIn) -> dict[str, Any]:
    result = situations.check(learner.known[sid], seed, body.code)
    if result.get("almost"):
        return result  # a reading task: the answer is right but for spaces or letter case, so it can be corrected
    item = situations.item_id(sid, seed)
    me.add_event(attempt.chapter, item, "check", {"passed": result["passed"], "failed": [result["mistake"] or ""]})
    if result.get("settled") and not result["passed"] and attempt.outcome == "open":
        me.add_event(attempt.chapter, item, "reveal", {})
    return result


@router.post("/api/situations/{sid}/{seed}/reveal")
def situation_reveal(ctx: Ctx, me: Me, attempt: Attempt, sid: str, seed: int) -> dict[str, Any]:
    me.add_event(attempt.chapter, situations.item_id(sid, seed), "reveal", {})
    after = Coach(ctx.library, me)  # read again: the event changed the attempt
    return after.view(_attempt(after, sid, seed))


# --- challenges --------------------------------------------------------------------


def _record(learner: Learner, cid: str, seed: int) -> challenges.Record:
    return there(learner.record(cid, seed), "ezt a feladatot még nem kaptad meg")


Record = Annotated[challenges.Record, Depends(_record)]


def _log(me: Store, record: challenges.Record, kind: str, payload: dict[str, Any]) -> None:
    a = record.attempt
    me.add_event(a.chapter, challenges.item_id(a.situation, a.seed), kind, payload)


def _view_again(ctx: Ctx, me: Store, cid: str, seed: int) -> dict[str, Any]:
    after = Coach(ctx.library, me)
    return after.challenge_view(_record(after, cid, seed))


@router.get("/api/challenges")
def challenge_list(learner: Learner) -> dict[str, Any]:
    """The problems that combine several chapters, and how the learner did (ADR 0025)."""
    return learner.challenge_overview()


@router.post("/api/challenges/draw")
def challenge_draw(learner: Learner) -> dict[str, Any]:
    drawn = learner.draw_challenge()
    if drawn is None:
        raise HTTPException(409, "ehhez még több fejezetet kell gyakorolnod")
    return drawn


@router.get("/api/challenges/{cid}/{seed}")
def challenge(learner: Learner, record: Record) -> dict[str, Any]:
    return learner.challenge_view(record)


@router.post("/api/challenges/{cid}/{seed}/trial")
def challenge_trial(learner: Learner, me: Me, record: Record, cid: str, seed: int, body: TrialIn) -> dict[str, Any]:
    """Is the output the learner expects for their own input right?"""
    result = challenges.try_out(learner.challenges[cid], seed, body.stdin, body.expected)
    if result["verdict"] in ("right", "wrong", "undefined"):
        _log(me, record, "trial", {"stdin": body.stdin, "expected": body.expected, **result})
    return {"verdict": result["verdict"], "catches": len(result["catches"])}


@router.post("/api/challenges/{cid}/{seed}/trials")
def challenge_trials(record: Record, body: CodeIn) -> list[dict[str, Any]]:
    """The learner's program on the learner's own trials; it does not count as a check."""
    return challenges.run_trials(body.code, record.trials)


@router.post("/api/challenges/{cid}/{seed}/hint")
def challenge_hint(ctx: Ctx, me: Me, record: Record, cid: str, seed: int) -> dict[str, Any]:
    if record.hints < challenges.HELP_STEPS:
        _log(me, record, "hint", {"level": record.hints + 1})
    return _view_again(ctx, me, cid, seed)


@router.post("/api/challenges/{cid}/{seed}/check")
def challenge_check(learner: Learner, me: Me, record: Record, cid: str, seed: int, body: CodeIn) -> dict[str, Any]:
    result = situations.check(learner.challenges[cid], seed, body.code)
    _log(me, record, "check", {"passed": result["passed"], "failed": [result["mistake"] or ""]})
    return result


@router.post("/api/challenges/{cid}/{seed}/reveal")
def challenge_reveal(ctx: Ctx, me: Me, record: Record, cid: str, seed: int) -> dict[str, Any]:
    _log(me, record, "reveal", {})
    return _view_again(ctx, me, cid, seed)
