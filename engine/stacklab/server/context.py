"""What the routes share, and how a route asks for it.

A route names what it needs in its signature: ``Ctx`` (the course and the
profiles), ``Me`` (the store of the learner the page works for) or ``Learner``
(that learner's measurement). FastAPI builds it for each request.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Annotated

from fastapi import Depends, HTTPException, Request

from stacklab.config import Config
from stacklab.server.coach import Coach
from stacklab.server.content import Library
from stacklab.server.search import Search
from stacklab.storage.profiles import Profiles
from stacklab.storage.shelf import Shelf
from stacklab.storage.store import Store

PROFILE_HEADER = "x-stacklab-profile"


@dataclass(frozen=True)
class Context:
    root: Path
    config: Config
    library: Library
    search: Search
    profiles: Profiles
    shelf: Shelf

    @classmethod
    def load(cls, root: Path, config: Config) -> Context:
        userdata = config.userdata or (root.parent / "userdata")
        library = Library.load(root, config)
        return cls(root, config, library, Search(library), Profiles(userdata), Shelf(userdata))


def _context(request: Request) -> Context:
    found: Context = request.app.state.context
    return found


Ctx = Annotated[Context, Depends(_context)]


def _profile_id(request: Request, ctx: Ctx) -> str:
    """The learner the page works for. Each page names its own, so two tabs can serve two learners."""
    pid = request.headers.get(PROFILE_HEADER, "")
    if not ctx.profiles.exists(pid):
        raise HTTPException(428, "válassz profilt")
    return pid


ProfileId = Annotated[str, Depends(_profile_id)]


def _store(ctx: Ctx, pid: ProfileId) -> Store:
    return ctx.profiles.store(pid)


Me = Annotated[Store, Depends(_store)]


def _coach(ctx: Ctx, me: Me) -> Coach:
    return Coach(ctx.library, me)


Learner = Annotated[Coach, Depends(_coach)]


def refused[T](action: Callable[[], T], error: type[Exception] | tuple[type[Exception], ...], status: int = 422) -> T:
    """Run an action; what it refuses is a message for the learner, not a server error."""
    try:
        return action()
    except error as exc:
        raise HTTPException(status, str(exc)) from exc


def there[T](found: T | None, message: str = "no such task") -> T:
    if found is None:
        raise HTTPException(404, message)
    return found
