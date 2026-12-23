"""The API, one router per topic."""

from fastapi import APIRouter

from stacklab.server.routes import chapters, docs, figures, notes, practice, problems, profiles, progress

ALL: tuple[APIRouter, ...] = (
    profiles.router,
    progress.router,
    problems.router,
    chapters.router,
    practice.router,
    figures.router,
    notes.router,
    docs.router,
)
