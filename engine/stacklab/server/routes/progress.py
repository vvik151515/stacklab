"""What the learner knows, what is due again, and what they did."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from stacklab.learning import assess
from stacklab.server.bodies import MAX_CODE
from stacklab.server.context import Ctx, Learner, Me, there
from stacklab.storage.store import KINDS, NOTE_MAX

router = APIRouter()


class EventIn(BaseModel):
    chapter: str = Field(max_length=20)
    item: str = Field(max_length=80)
    kind: str
    payload: dict[str, Any] = Field(default_factory=dict)


class TestIn(BaseModel):
    answers: dict[str, list[int]] = Field(max_length=100)


class ReviewIn(BaseModel):
    chapter: str = Field(max_length=20)
    item: str = Field(max_length=80)
    choice: list[int] = Field(max_length=20)
    confidence: str | None = Field(default=None, max_length=10)


class LessonIn(BaseModel):
    chapter: str = Field(max_length=20)
    item: str = Field(max_length=80)
    text: str = Field(max_length=NOTE_MAX)


class SaveCodeIn(BaseModel):
    chapter: str = Field(max_length=20)
    item: str = Field(max_length=80)
    source: str = Field(max_length=MAX_CODE)


class PositionIn(BaseModel):
    chapter: str = Field(max_length=20)
    anchor: str = Field(max_length=200)


@router.get("/api/knowledge")
def knowledge(learner: Learner) -> dict[str, Any]:
    """The learner's level in every chapter that can be opened."""
    return learner.knowledge()


@router.get("/api/next")
def next_steps(learner: Learner) -> dict[str, Any]:
    """What to do next, each step with its reason, and the state of the new situations."""
    return learner.overview()


@router.get("/api/review")
def review(learner: Learner) -> dict[str, Any]:
    """The learned objectives that are due today (ADR 0019)."""
    return learner.review()


@router.post("/api/review")
def review_answer(learner: Learner, body: ReviewIn) -> dict[str, Any]:
    result = learner.answer_review(body.chapter, body.item, body.choice, body.confidence)
    return there(result, "ez a kérdés nem ismételhető")


@router.get("/api/mistakes")
def mistake_list(learner: Learner) -> dict[str, Any]:
    """What went wrong so far, what became of it, and what the learner wrote about it (ADR 0024)."""
    return learner.mistake_rows()


@router.post("/api/mistakes/lesson")
def mistake_lesson(learner: Learner, body: LessonIn) -> dict[str, str]:
    if not learner.add_lesson(body.chapter, body.item, body.text):
        raise HTTPException(404, "ehhez a feladathoz nincs feljegyzett hiba")
    return {"status": "ok"}


@router.get("/api/assessment/{cid}")
def assessment(learner: Learner, cid: str) -> dict[str, Any]:
    result: dict[str, Any] = there(learner.chapter(cid), f"no chapter {cid}")["assessment"]
    return result


@router.post("/api/tests/{cid}/{phase}")
def take_test(ctx: Ctx, me: Me, cid: str, phase: str, body: TestIn) -> dict[str, Any]:
    """Grades a pre- or post-test on the server, from the chapter's own answer key."""
    if phase not in ("pre", "post"):
        raise HTTPException(404, "phase is pre or post")
    data = there(ctx.library.chapter(cid), f"no chapter {cid}")
    pool = {i.id: i for i in assess.test_items(assess.items(data["body"]))}
    if set(body.answers) != set(pool):
        unknown = sorted(set(body.answers) - set(pool))
        raise HTTPException(422, f"answer every test question once (unknown: {unknown})")
    results = {}
    for iid, choice in body.answers.items():
        correct = assess.grade(pool[iid], choice)
        me.add_event(cid, iid, f"{phase}test", {"choice": choice, "correct": correct})
        results[iid] = correct
    return {"phase": phase, "right": sum(results.values()), "total": len(results), "results": results}


@router.post("/api/events")
def event(me: Me, body: EventIn) -> dict[str, str]:
    if body.kind not in KINDS:
        raise HTTPException(422, f"unknown event kind {body.kind}")
    me.add_event(body.chapter, body.item, body.kind, body.payload)
    return {"status": "ok"}


@router.put("/api/code")
def save_code(me: Me, body: SaveCodeIn) -> dict[str, str]:
    me.save_code(body.chapter, body.item, body.source)
    return {"status": "ok"}


@router.put("/api/position")
def save_position(me: Me, body: PositionIn) -> dict[str, str]:
    me.save_position(body.chapter, body.anchor)
    return {"status": "ok"}
