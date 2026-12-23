"""The local server: puts the guard, the shared state, the API and the page together.

It is bound to 127.0.0.1 only (requirements, ADR 0004). See ``guard`` for who
may talk to it, ``context`` for what the routes share, and ``routes`` for the
API itself.
"""

from __future__ import annotations

import secrets
from pathlib import Path

from fastapi import FastAPI, HTTPException, Response
from fastapi.responses import FileResponse, HTMLResponse

from stacklab.config import Config
from stacklab.server import guard, routes
from stacklab.server.context import Context

TOKEN_PLACEHOLDER = "__STACKLAB_TOKEN__"  # noqa: S105 - replaced by the per-start token


def create_app(root: Path, config: Config, web_dist: Path | None, port: int, token: str | None = None) -> FastAPI:
    token = token or secrets.token_urlsafe(24)
    context = Context.load(root, config)
    adopted = context.profiles.adopt_legacy()
    if adopted:
        print(f'StackLab: your data so far is now the profile "{adopted["name"]}" (the old file is unchanged)')
    app = FastAPI(title="StackLab", docs_url=None, redoc_url=None, openapi_url=None)
    app.state.token = token
    app.state.context = context
    guard.install(app, port, token)
    for router in routes.ALL:
        app.include_router(router)
    if web_dist is not None and (web_dist / "index.html").is_file():
        serve_page(app, web_dist.resolve(), token)
    return app


def serve_page(app: FastAPI, dist: Path, token: str) -> None:
    """The built web reader. Every address that is not a file is one of its own pages."""

    @app.get("/{rel:path}", response_model=None)
    def web(rel: str) -> Response:
        if rel.startswith("api/"):
            raise HTTPException(404, "no such API route")
        target = (dist / rel).resolve()
        if rel and target.is_relative_to(dist) and target.is_file():
            return FileResponse(target)
        if rel.startswith("assets/"):
            raise HTTPException(404, "no such file")  # a page from before an update: it has to load again
        # read on every request: a rebuild renames the hashed assets the page links to
        index = (dist / "index.html").read_text(encoding="utf-8").replace(TOKEN_PLACEHOLDER, token)
        return HTMLResponse(index)
