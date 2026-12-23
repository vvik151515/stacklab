"""Who may talk to the server.

The server runs the learner's code, so another web page must not reach it
through the learner's browser. Two checks stand in front of every route:

- the ``Host`` header must be the loopback address the server listens on
  (protects against DNS rebinding);
- every API call must carry the token that the server generated at start
  and wrote into the page it served (a cross-site page cannot read it).
"""

from __future__ import annotations

import secrets
from typing import Any

from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse

from stacklab.storage.shelf import PAGES

TOKEN_HEADER = "x-stacklab-token"  # noqa: S105 - a header name, not a secret
# <img> and download links cannot send headers: a GET of these may carry the token as ?t=.
LINKABLE = ("/api/assets/", "/api/export/", "/api/profile-export/")

# The page may load and call only this server, so the browser itself stops a request to any other address.
# Inline styles are allowed because the code editor creates its own.
PAGE_POLICY = (
    "default-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self' data:; "
    "object-src 'none'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'"
)

# The offline documentation runs its own scripts (search, copy button). "sandbox" without allow-same-origin gives it an
# origin of its own, so they cannot read this page's token or the learner's data. Links to the web open in a new tab.
SHELF_POLICY = (
    "sandbox allow-scripts allow-forms allow-popups allow-popups-to-escape-sandbox; default-src 'none'; "
    "script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; "
    "font-src 'self' data:; base-uri 'none'; form-action 'self'; frame-ancestors 'none'"
)


def refusal(request: Request, hosts: set[str], token: str) -> str | None:
    """Why this request may not go on, or ``None``."""
    if request.headers.get("host") not in hosts:
        return "unexpected Host header"
    path = request.url.path
    if path.startswith("/api/"):
        given = request.headers.get(TOKEN_HEADER, "")
        if not given and request.method == "GET" and path.startswith(LINKABLE):
            given = request.query_params.get("t", "")
        if not secrets.compare_digest(given, token):
            return "missing or wrong session token"
    return None


def install(app: FastAPI, port: int, token: str) -> None:
    hosts = {f"127.0.0.1:{port}", f"localhost:{port}"}

    @app.middleware("http")
    async def guard(request: Request, call_next: Any) -> Response:
        reason = refusal(request, hosts, token)
        if reason is not None:
            return JSONResponse({"detail": reason}, status_code=403)
        response: Response = await call_next(request)
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "no-referrer"
        shelf = request.url.path.startswith(PAGES)
        response.headers["Content-Security-Policy"] = SHELF_POLICY if shelf else PAGE_POLICY
        return response
