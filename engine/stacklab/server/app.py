"""FastAPI application. Bound to 127.0.0.1 only (requirements, ADR 0004).

Two guards stop other web pages from using the code runner through the
learner's browser:

- the Host header must be the loopback address the server listens on
  (protects against DNS rebinding);
- every API call must carry the token that the server generated at start
  and wrote into the page it served (a cross-site page cannot read it).
"""

from __future__ import annotations

import re
import secrets
import textwrap
from collections.abc import Callable
from datetime import date
from pathlib import Path
from typing import Annotated, Any, Literal
from urllib.parse import quote

from fastapi import FastAPI, HTTPException, Query, Request, Response
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse
from pydantic import BaseModel, Field

from stacklab import registry
from stacklab.config import Config
from stacklab.core import files
from stacklab.lab import checks, errors, folder, sandbox, table, trace
from stacklab.learning import assess, challenges, planning, puzzle, situations
from stacklab.server.coach import Coach
from stacklab.server.content import Library
from stacklab.server.search import Search
from stacklab.storage import backup
from stacklab.storage.profiles import MAX_IMPORT, SUFFIX, ProfileError, Profiles
from stacklab.storage.shelf import DOCS, PAGES, SOURCE, Shelf, ShelfError
from stacklab.storage.store import CLARITY, DIFFICULTY, KINDS, NOTE_MAX, PROBLEMS, QUOTE_MAX, Store
from stacklab.viz import (
    bits,
    clocks,
    encoding,
    gitboard,
    grammar,
    jsonscan,
    nextword,
    numberline,
    sampling,
    signature,
    terminal,
    tokenizer,
)

TOKEN_HEADER = "x-stacklab-token"  # noqa: S105 - a header name, not a secret
TOKEN_PLACEHOLDER = "__STACKLAB_TOKEN__"  # noqa: S105 - replaced by the per-start token
MAX_CODE = 50_000
LINKABLE = ("/api/assets/", "/api/export/", "/api/profile-export/")
PROFILE_HEADER = "x-stacklab-profile"


class FileIn(BaseModel):
    name: str = Field(max_length=100)
    text: str = Field(max_length=50_000)
    encoding: str = Field(default="utf-8", max_length=20)
    newline: str = Field(default="lf", max_length=4)


class RunIn(BaseModel):
    code: str = Field(max_length=MAX_CODE)
    stdin: str = Field(default="", max_length=10_000)
    chapter: str | None = None
    data: str | None = Field(default=None, max_length=500)  # the example's data= parameter
    files: list[FileIn] = Field(default_factory=list, max_length=12)


class CodeIn(BaseModel):
    code: str = Field(max_length=MAX_CODE)
    data: str | None = Field(default=None, max_length=500)
    stdin: str = Field(default="", max_length=10_000)


class CaseIn(BaseModel):
    """A test case of a chapter's task: keyboard input, starting values by name, or a call (ADR 0032)."""

    stdin: str = Field(default="", max_length=4000)
    values: dict[str, str] = Field(default_factory=dict, max_length=20)
    call: str = Field(default="", max_length=1000)
    expected: str = Field(default="", max_length=4000)  # what is printed, or the value of the call
    # only for a task with files: their texts (``None``: not there), what the program leaves in the ones it writes,
    # and the parts the learner said nothing about
    files: dict[str, Annotated[str, Field(max_length=4000)] | None] = Field(default_factory=dict, max_length=12)
    written: dict[str, Annotated[str, Field(max_length=4000)]] = Field(default_factory=dict, max_length=12)
    unsaid: list[Annotated[str, Field(max_length=100)]] = Field(default_factory=list, max_length=12)

    def said(self) -> dict[str, str]:
        return {planning.SCREEN: self.expected, **self.written}

    def label(self) -> str:
        if self.files:
            typed = [self.stdin.strip()] if self.stdin.strip() else []
            texts = [
                f"{k}: nincs ott" if v is None else f"{k}:\n{v.strip() or '(üres)'}" for k, v in self.files.items()
            ]
            return "\n\n".join(typed + texts)
        return self.call or self.stdin or ", ".join(f"{k} = {v}" for k, v in self.values.items())


class CasesIn(BaseModel):
    code: str = Field(max_length=MAX_CODE)
    trials: list[CaseIn] = Field(max_length=20)


class TrialIn(BaseModel):
    stdin: str = Field(max_length=4000)
    expected: str = Field(min_length=1, max_length=4000)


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


class PieceIn(BaseModel):
    text: str = Field(max_length=MAX_CODE)
    depth: int = Field(ge=0, le=12)


class PuzzleIn(BaseModel):
    placed: list[PieceIn] = Field(max_length=60)
    data: str | None = Field(default=None, max_length=200)


class TableIn(BaseModel):
    rows: list[list[Annotated[str, Field(max_length=200)]]] = Field(max_length=40)


class SaveCodeIn(BaseModel):
    chapter: str = Field(max_length=20)
    item: str = Field(max_length=80)
    source: str = Field(max_length=MAX_CODE)


class PositionIn(BaseModel):
    chapter: str = Field(max_length=20)
    anchor: str = Field(max_length=200)


class FeedbackIn(BaseModel):
    chapter: str = Field(max_length=40)
    section: str = Field(max_length=200)
    title: str = Field(max_length=300)
    clarity: str | None = None
    difficulty: str | None = None
    problems: list[str] = Field(default_factory=list, max_length=20)
    note: str = Field(default="", max_length=NOTE_MAX)


class NoteIn(BaseModel):
    chapter: str = Field(max_length=20)
    section: str = Field(min_length=1, max_length=200)
    title: str = Field(max_length=300)
    quote: str = Field(default="", max_length=QUOTE_MAX)
    nth: int = Field(default=0, ge=0, le=10_000)
    text: str = Field(default="", max_length=NOTE_MAX)


class NoteTextIn(BaseModel):
    text: str = Field(max_length=NOTE_MAX)


class NameIn(BaseModel):
    name: str = Field(max_length=200)


class ResetIn(BaseModel):
    scope: str = Field(max_length=20)
    chapter: str | None = Field(default=None, max_length=20)
    items: list[str] = Field(default_factory=list, max_length=5)


class SamplingIn(BaseModel):
    tokens: list[str] = Field(min_length=1, max_length=20)
    logits: list[float] = Field(min_length=1, max_length=20)
    temperature: float = Field(default=1.0, ge=0, le=5)
    top_k: int | None = Field(default=0, ge=0, le=20)  # 0 or null: no top-k filter
    top_p: float = Field(default=1.0, gt=0, le=1)
    seed: int = Field(default=0, ge=0, le=10**9)
    draws: int = Field(default=20, ge=1, le=200)


class BitsIn(BaseModel):
    value: int = Field(ge=0, lt=2**16)
    width: Literal[4, 8, 16] = 8
    mask: int | None = Field(default=None, ge=0, lt=2**16)
    op: Literal["&", "|", "^"] = "&"


Codec = Literal["utf-8", "cp1250", "cp1252", "cp852", "latin-1", "ascii"]


class EncodingIn(BaseModel):
    text: str = Field(max_length=60)
    write: Codec = "utf-8"
    read: Codec | None = None


class NextWordIn(BaseModel):
    text: str = Field(max_length=1000)
    path: list[Annotated[str, Field(max_length=60)]] = Field(default=[], max_length=40)
    context: int = Field(default=1, ge=1, le=3)


Name = Annotated[str, Field(max_length=200)]


class TerminalIn(BaseModel):
    dirs: list[Name] = Field(min_length=1, max_length=40)
    files: dict[Name, Annotated[str, Field(max_length=600)]] = Field(default={}, max_length=40)
    cwd: Name
    line: str = Field(max_length=120)


class SignatureIn(BaseModel):
    header: str = Field(max_length=300)
    call: str = Field(max_length=200)


class GrammarIn(BaseModel):
    rules: str = Field(max_length=1000)
    text: str = Field(max_length=80)


Texts = Annotated[dict[Name, Annotated[str, Field(max_length=200)]], Field(max_length=20)]


class CommitIn(BaseModel):
    id: str = Field(max_length=40)
    message: str = Field(max_length=200)
    files: Texts


class GitBoardIn(BaseModel):
    work: Texts = {}
    index: Texts = {}
    commits: list[CommitIn] = Field(default=[], max_length=60)
    line: str = Field(max_length=200)


class NumberLineIn(BaseModel):
    test: str = Field(max_length=120)
    first: int = Field(ge=-100, le=10_000)
    last: int = Field(ge=-100, le=10_000)


class ClocksIn(BaseModel):
    start: str = Field(max_length=40)
    every: int = Field(ge=1, le=1440)
    count: int = Field(ge=1, le=clocks.MAX_FRAMES)
    zones: list[str] = Field(min_length=1, max_length=clocks.MAX_PLACES)


class JsonScanIn(BaseModel):
    text: str = Field(max_length=4000)


class TokenizerIn(BaseModel):
    corpus: str = Field(min_length=1, max_length=2000)
    merges: int = Field(default=10, ge=0, le=60)
    word: str = Field(default="", max_length=60)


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


def create_app(root: Path, config: Config, web_dist: Path | None, port: int, token: str | None = None) -> FastAPI:
    token = token or secrets.token_urlsafe(24)
    library = Library.load(root, config)
    searcher = Search(library)
    userdata = config.userdata or (root.parent / "userdata")
    profiles = Profiles(userdata)
    shelf = Shelf(userdata)
    adopted = profiles.adopt_legacy()
    if adopted:
        print(f'StackLab: your data so far is now the profile "{adopted["name"]}" (the old file is unchanged)')
    allowed_hosts = {f"127.0.0.1:{port}", f"localhost:{port}"}
    app = FastAPI(title="StackLab", docs_url=None, redoc_url=None, openapi_url=None)
    app.state.token = token

    @app.middleware("http")
    async def guard(request: Request, call_next: Any) -> Response:
        if request.headers.get("host") not in allowed_hosts:
            return JSONResponse({"detail": "unexpected Host header"}, status_code=403)
        if request.url.path.startswith("/api/"):
            given = request.headers.get(TOKEN_HEADER, "")
            # <img> and download links cannot send headers: those GETs may carry the token as ?t=.
            if not given and request.method == "GET" and request.url.path.startswith(LINKABLE):
                given = request.query_params.get("t", "")
            if not secrets.compare_digest(given, token):
                return JSONResponse({"detail": "missing or wrong session token"}, status_code=403)
        response: Response = await call_next(request)
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["Content-Security-Policy"] = (
            SHELF_POLICY if request.url.path.startswith(PAGES) else PAGE_POLICY
        )
        return response

    def profile_id(request: Request) -> str:
        """The learner the page works for. Each page names its own, so two tabs can serve two learners."""
        pid = request.headers.get(PROFILE_HEADER, "")
        if not profiles.exists(pid):
            raise HTTPException(428, "válassz profilt")
        return pid

    def me(request: Request) -> Store:
        return profiles.store(profile_id(request))

    @app.get("/api/profiles")
    def profile_list() -> dict[str, Any]:
        rows, sources, names = profiles.all(), library.sources(), {c.id: c.hu for c in library.reg.chapters}
        for p in rows:
            # the bookmark; without one, the chapter practised last
            practised = max(p["chapters"], key=lambda c: p["chapters"][c]["last"], default=None)
            cid = (p["last_position"] or {}).get("chapter") or practised
            p["last_chapter"] = (
                {"id": cid, "number": library.reg.number(cid), "hu": names[cid]} if cid in sources else None
            )
        first = next((c for c in library.reg.path if c in sources), None)
        return {"profiles": rows, "deleted": profiles.deleted(), "first_chapter": first}

    @app.post("/api/profiles")
    def profile_create(body: NameIn) -> dict[str, Any]:
        return answer(lambda: profiles.create(body.name))

    @app.post("/api/profiles/import")
    async def profile_import(request: Request) -> dict[str, Any]:
        blob = bytearray()
        async for chunk in request.stream():
            blob += chunk
            if len(blob) > MAX_IMPORT:
                raise HTTPException(413, "a fájl túl nagy")
        return answer(lambda: profiles.import_file(bytes(blob)))

    @app.post("/api/profiles/{pid}/open")
    def profile_open(pid: str) -> dict[str, Any]:
        return answer(lambda: profiles.open(pid))

    @app.put("/api/profiles/{pid}")
    def profile_rename(pid: str, body: NameIn) -> dict[str, Any]:
        return answer(lambda: profiles.rename(pid, body.name))

    @app.delete("/api/profiles/{pid}")
    def profile_delete(pid: str) -> dict[str, Any]:
        return answer(lambda: profiles.delete(pid))

    @app.post("/api/profiles-deleted/{pid}/restore")
    def profile_undelete(pid: str) -> dict[str, Any]:
        return answer(lambda: profiles.undelete(pid))

    @app.delete("/api/profiles-deleted/{pid}")
    def profile_purge(pid: str) -> dict[str, Any]:
        answer(lambda: profiles.purge(pid))
        return {"status": "ok"}

    @app.get("/api/profile-export/{pid}")
    def profile_export(pid: str) -> Response:
        name = answer(lambda: profiles.get(pid))["name"]
        blob = answer(lambda: profiles.export(pid))
        stem = re.sub(r'[\\/:*?"<>|\x00-\x1f]', "_", name)
        return Response(
            blob,
            media_type="application/octet-stream",
            headers={"Content-Disposition": f"attachment; filename*=UTF-8''{quote(f'{stem} {date.today()}{SUFFIX}')}"},
        )

    @app.post("/api/reset")
    def reset(request: Request, body: ResetIn) -> dict[str, Any]:
        """Forget an exercise, a chapter, the knowledge profile or everything, after a backup."""
        pid = profile_id(request)
        try:
            before = backup.create(profiles.db(pid), "before-reset")
            removed = me(request).reset(body.scope, body.chapter, body.items)
        except (ValueError, OSError) as exc:
            raise HTTPException(422, str(exc)) from exc
        return {"removed": removed, "before": before["name"]}

    @app.get("/api/knowledge")
    def knowledge(request: Request) -> dict[str, Any]:
        """The learner's level in every chapter that can be opened."""
        return Coach(library, me(request)).knowledge()

    @app.get("/api/next")
    def next_steps(request: Request) -> dict[str, Any]:
        """What to do next, each step with its reason, and the state of the new situations."""
        return Coach(library, me(request)).overview()

    @app.get("/api/review")
    def review(request: Request) -> dict[str, Any]:
        """The learned objectives that are due today (ADR 0019)."""
        return Coach(library, me(request)).review()

    @app.post("/api/review")
    def review_answer(request: Request, body: ReviewIn) -> dict[str, Any]:
        result = Coach(library, me(request)).answer_review(body.chapter, body.item, body.choice, body.confidence)
        if result is None:
            raise HTTPException(404, "ez a kérdés nem ismételhető")
        return result

    @app.get("/api/mistakes")
    def mistake_list(request: Request) -> dict[str, Any]:
        """What went wrong so far, what became of it, and what the learner wrote about it (ADR 0024)."""
        return Coach(library, me(request)).mistake_rows()

    @app.post("/api/mistakes/lesson")
    def mistake_lesson(request: Request, body: LessonIn) -> dict[str, str]:
        if not Coach(library, me(request)).add_lesson(body.chapter, body.item, body.text):
            raise HTTPException(404, "ehhez a feladathoz nincs feljegyzett hiba")
        return {"status": "ok"}

    @app.post("/api/situations/draw")
    def situation_draw(request: Request, objective: str | None = None) -> dict[str, Any]:
        drawn = Coach(library, me(request)).draw(objective)
        if drawn is None:
            raise HTTPException(409, "előbb oldj meg legalább egy feladatot egy fejezetben")
        return drawn

    def attempt(request: Request, sid: str, seed: int) -> tuple[Coach, situations.Attempt]:
        coach = Coach(library, me(request))
        found = coach.attempt(sid, seed)
        if found is None:
            raise HTTPException(404, "ezt a helyzetet még nem kaptad meg")
        return coach, found

    @app.get("/api/situations/{sid}/{seed}")
    def situation(request: Request, sid: str, seed: int) -> dict[str, Any]:
        coach, found = attempt(request, sid, seed)
        return coach.view(found)

    @app.post("/api/situations/{sid}/{seed}/check")
    def situation_check(request: Request, sid: str, seed: int, body: CodeIn) -> dict[str, Any]:
        coach, found = attempt(request, sid, seed)
        result = situations.check(coach.known[sid], seed, body.code)
        if result.get("almost"):
            return result  # a reading task: the answer is right but for spaces or letter case, so it can be corrected
        item = situations.item_id(sid, seed)
        me(request).add_event(
            found.chapter, item, "check", {"passed": result["passed"], "failed": [result["mistake"] or ""]}
        )
        if result.get("settled") and not result["passed"] and found.outcome == "open":
            me(request).add_event(found.chapter, item, "reveal", {})
        return result

    @app.post("/api/situations/{sid}/{seed}/reveal")
    def situation_reveal(request: Request, sid: str, seed: int) -> dict[str, Any]:
        _, found = attempt(request, sid, seed)
        me(request).add_event(found.chapter, situations.item_id(sid, seed), "reveal", {})
        return situation(request, sid, seed)

    @app.get("/api/challenges")
    def challenge_list(request: Request) -> dict[str, Any]:
        """The problems that combine several chapters, and how the learner did (ADR 0025)."""
        return Coach(library, me(request)).challenge_overview()

    @app.post("/api/challenges/draw")
    def challenge_draw(request: Request) -> dict[str, Any]:
        drawn = Coach(library, me(request)).draw_challenge()
        if drawn is None:
            raise HTTPException(409, "ehhez még több fejezetet kell gyakorolnod")
        return drawn

    def record(request: Request, cid: str, seed: int) -> tuple[Coach, challenges.Record]:
        coach = Coach(library, me(request))
        found = coach.record(cid, seed)
        if found is None:
            raise HTTPException(404, "ezt a feladatot még nem kaptad meg")
        return coach, found

    def log(request: Request, r: challenges.Record, kind: str, payload: dict[str, Any]) -> None:
        a = r.attempt
        me(request).add_event(a.chapter, challenges.item_id(a.situation, a.seed), kind, payload)

    @app.get("/api/challenges/{cid}/{seed}")
    def challenge(request: Request, cid: str, seed: int) -> dict[str, Any]:
        coach, found = record(request, cid, seed)
        return coach.challenge_view(found)

    @app.post("/api/challenges/{cid}/{seed}/trial")
    def challenge_trial(request: Request, cid: str, seed: int, body: TrialIn) -> dict[str, Any]:
        """Is the output the learner expects for their own input right?"""
        coach, found = record(request, cid, seed)
        result = challenges.try_out(coach.challenges[cid], seed, body.stdin, body.expected)
        if result["verdict"] in ("right", "wrong", "undefined"):
            log(request, found, "trial", {"stdin": body.stdin, "expected": body.expected, **result})
        return {"verdict": result["verdict"], "catches": len(result["catches"])}

    @app.post("/api/challenges/{cid}/{seed}/trials")
    def challenge_trials(request: Request, cid: str, seed: int, body: CodeIn) -> list[dict[str, Any]]:
        """The learner's program on the learner's own trials; it does not count as a check."""
        _, found = record(request, cid, seed)
        return challenges.run_trials(body.code, found.trials)

    @app.post("/api/challenges/{cid}/{seed}/hint")
    def challenge_hint(request: Request, cid: str, seed: int) -> dict[str, Any]:
        _, found = record(request, cid, seed)
        if found.hints < challenges.HELP_STEPS:
            log(request, found, "hint", {"level": found.hints + 1})
        return challenge(request, cid, seed)

    @app.post("/api/challenges/{cid}/{seed}/check")
    def challenge_check(request: Request, cid: str, seed: int, body: CodeIn) -> dict[str, Any]:
        coach, found = record(request, cid, seed)
        result = situations.check(coach.challenges[cid], seed, body.code)
        log(request, found, "check", {"passed": result["passed"], "failed": [result["mistake"] or ""]})
        return result

    @app.post("/api/challenges/{cid}/{seed}/reveal")
    def challenge_reveal(request: Request, cid: str, seed: int) -> dict[str, Any]:
        _, found = record(request, cid, seed)
        log(request, found, "reveal", {})
        return challenge(request, cid, seed)

    @app.get("/api/library")
    def library_overview(request: Request) -> dict[str, Any]:
        library.reg = Library.load(root, config).reg  # pick up registry edits without a restart
        return {**library.overview(), "summary": me(request).summary()}

    @app.get("/api/chapters/{cid}")
    def chapter(request: Request, cid: str) -> dict[str, Any]:
        data = library.chapter(cid)
        if data is None:
            raise HTTPException(404, f"no chapter {cid}")
        data["progress"] = me(request).progress(cid)
        data["shelf"] = {"source": SOURCE, "pages": PAGES} if shelf.installed else None
        thread = data["path"]["thread"]
        if thread and thread["previous"]:
            # the learner continues their own program: the latest one they wrote before this chapter
            earlier = [c for c in thread["chapters"] if c["number"] is not None]
            earlier = earlier[: [c["id"] for c in earlier].index(cid)] if cid in {c["id"] for c in earlier} else []
            store = me(request)
            skipped: list[int] = []
            thread["own_start"] = None
            for c in reversed(earlier):
                own = store.progress(c["id"])["code"].get(thread["item"])
                if own:
                    thread.update(own_start=own, own_number=c["number"], skipped=sorted(skipped))
                    break
                skipped.append(c["number"])
        return data

    @app.get("/api/assets/{cid}/{rel:path}")
    def asset(cid: str, rel: str) -> FileResponse:
        path = library.asset(cid, rel)
        if path is None:
            raise HTTPException(404, "no such asset")
        return FileResponse(path)

    def data_files(cid: str | None, spec: str | None, item: str = "") -> dict[str, str | bytes]:
        """The files of the chapter that belong next to a program; ``item`` is the task its ``file`` blocks are for."""
        if not spec and not item:
            return {}
        src = library.sources().get(cid or "")
        if src is None:
            raise HTTPException(404, f"no chapter {cid}")
        try:
            return {**sandbox.chapter_data(src.dir, spec), **library.files(src, item)}
        except ValueError as exc:
            raise HTTPException(422, str(exc)) from exc

    def beside(body: RunIn) -> dict[str, str | bytes]:
        """The learner may have rewritten the files shown next to the program, so they come with the request."""
        try:
            own = {f.name: files.encode(f.text, f.encoding, f.newline) for f in body.files if files.safe(f.name)}
        except ValueError as exc:
            raise HTTPException(422, f"Ezt a fájlt így nem lehet elmenteni: {exc}") from exc
        return {**data_files(body.chapter, body.data), **own}

    @app.post("/api/run")
    def run(body: RunIn) -> dict[str, Any]:
        r = sandbox.run_code(body.code, timeout=5.0, stdin=body.stdin, data=beside(body))
        explanation = errors.explain_type("Timeout") if r.timed_out else errors.explain_stderr(r.stderr)
        return {
            "exit_code": r.exit_code,
            "timed_out": r.timed_out,
            "stdout": r.stdout,
            "stderr": r.stderr.replace(str(Path.cwd()), "."),
            "seconds": round(r.seconds, 3),
            "written": r.written,
            "explanation": explanation,
        }

    def task(cid: str, exercise: str) -> tuple[dict[str, Any], str, list[str]]:
        found = library.planning_task(cid, exercise)
        if found is None:
            raise HTTPException(404, f"no test cases for {cid}/{exercise}")
        return found

    def case_of(shape: dict[str, Any], c: CaseIn) -> dict[str, Any]:
        try:
            if not any(text.strip() for text in c.said().values()):
                raise ValueError("írd be, minek kell történnie")
            return planning.case_of(shape, c.stdin, c.values, c.call, c.files)
        except ValueError as exc:
            raise HTTPException(422, str(exc)) from exc

    @app.post("/api/plan/{cid}/{exercise}/trial")
    def plan_trial(cid: str, exercise: str, body: CaseIn) -> dict[str, Any]:
        """Is the output the learner expects for their own case right? The right one is not told."""
        shape, reference, wrong = task(cid, exercise)
        case = case_of(shape, body)
        if "files" in shape:
            return planning.try_files(shape, reference, wrong, case, body.said())
        return planning.try_out(shape, reference, wrong, case, body.expected)

    @app.post("/api/plan/{cid}/{exercise}/run")
    def plan_run(cid: str, exercise: str, body: CasesIn) -> list[dict[str, Any]]:
        """The learner's program on the learner's own cases; it does not count as a check."""
        shape, _, _ = task(cid, exercise)
        trials = [
            {
                "case": case_of(shape, c),
                "label": c.label(),
                "expected": c.expected,
                "said": c.said(),
                "unsaid": c.unsaid,
            }
            for c in body.trials
        ]
        if "files" in shape:
            return planning.run_own_files(shape, body.code, trials)
        return planning.run_own(body.code, trials)

    @app.post("/api/trace")
    def trace_code(body: RunIn) -> dict[str, Any]:
        data = trace.trace(body.code, stdin=body.stdin, files=beside(body))
        del data["steps"]  # the page shows the views made from them
        return data

    @app.post("/api/check/{cid}/{exercise}")
    def check(request: Request, cid: str, exercise: str, body: CodeIn) -> dict[str, Any]:
        source = library.check_source(cid, exercise)
        if source is None:
            raise HTTPException(404, f"no automatic check for {cid}/{exercise}")
        if library.exercise(cid, exercise)[1].get("place") == "folder":
            try:
                result = folder.run_checks(source, folder.learner_path(body.code))
            except folder.FolderError as exc:
                raise HTTPException(422, str(exc)) from exc
        else:
            result = checks.run_checks(source, body.code, data=data_files(cid, body.data, exercise))
        work = {"work": result.pop("work")} if "work" in result else {}
        me(request).add_event(
            cid, exercise, "check", {"passed": result["passed"], "failed": failed_checks(result), **work}
        )
        return result

    @app.get("/api/puzzle/{cid}/{exercise}")
    def puzzle_pieces(cid: str, exercise: str) -> dict[str, Any]:
        return _there(library.puzzle(cid, exercise))[1]

    @app.post("/api/puzzle/{cid}/{exercise}")
    def puzzle_check(cid: str, exercise: str, body: PuzzleIn) -> dict[str, Any]:
        """The checks of the task on what was put together. It is help, so it does not count as an attempt."""
        reference, made = _there(library.puzzle(cid, exercise))
        parts = [textwrap.indent(x.text, "    " * x.depth) for x in body.placed]
        program = "\n".join(t for t in (made["before"], *parts, made["after"]) if t) + "\n"
        result = checks.run_checks(
            _there(library.check_source(cid, exercise)), program, data=data_files(cid, body.data, exercise)
        )
        return {"result": result, "right": puzzle.right_so_far(reference, made["before"], parts)}

    @app.post("/api/table/{cid}/{tid}")
    def table_check(cid: str, tid: str, body: TableIn) -> dict[str, Any]:
        """The values a learner expects, against a real run of the example. The right ones are not told."""
        return table.judge(_there(library.trace_table(cid, tid))[1], body.rows)

    @app.post("/api/folder/{cid}/{exercise}")
    def folder_start(cid: str, exercise: str, body: CodeIn) -> dict[str, str]:
        """Make the starting folder of an exercise where the learner asked for it (ADR 0029)."""
        script = library.start_script(cid, exercise)
        if script is None:
            raise HTTPException(404, f"no starting folder for {cid}/{exercise}")
        try:
            return {"folder": str(folder.create_start(script, body.code))}
        except (folder.FolderError, OSError) as exc:
            raise HTTPException(422, str(exc)) from exc

    @app.post("/api/rebuild/{cid}/{exercise}")
    def rebuild(request: Request, cid: str, exercise: str, body: CodeIn) -> dict[str, Any]:
        """A solved exercise written again: checked the same way, but no evidence for a level (ADR 0026)."""
        source = library.check_source(cid, exercise)
        if source is None or not Coach(library, me(request)).solved(cid, exercise):
            raise HTTPException(404, "csak korábban megoldott feladat írható újra")
        result = checks.run_checks(source, body.code, data=data_files(cid, body.data, exercise))
        me(request).add_event(cid, exercise, "rebuild", {"passed": result["passed"], "failed": failed_checks(result)})
        return result

    @app.post("/api/viz/sampling")
    def viz_sampling(body: SamplingIn) -> dict[str, Any]:
        if len(body.tokens) != len(body.logits):
            raise HTTPException(422, "tokens and logits differ in length")
        return sampling.sample(
            body.tokens,
            body.logits,
            temperature=body.temperature,
            top_k=body.top_k or 0,
            top_p=body.top_p,
            seed=body.seed,
            draws=body.draws,
        )

    @app.post("/api/viz/tokenizer")
    def viz_tokenizer(body: TokenizerIn) -> dict[str, Any]:
        result = tokenizer.train(body.corpus, body.merges)
        if body.word:
            result["encoded"] = tokenizer.encode(body.word, result["merges"])
        return result

    @app.post("/api/viz/jsonscan")
    def viz_jsonscan(body: JsonScanIn) -> dict[str, Any]:
        return jsonscan.scan(body.text)

    @app.post("/api/viz/bits")
    def viz_bits(body: BitsIn) -> dict[str, Any]:
        return bits.read(body.value, body.width, body.mask, body.op)

    @app.post("/api/viz/encoding")
    def viz_encoding(body: EncodingIn) -> dict[str, Any]:
        return encoding.show(body.text, body.write, body.read)

    @app.post("/api/viz/nextword")
    def viz_nextword(body: NextWordIn) -> dict[str, Any]:
        return nextword.show(body.text, body.path, body.context)

    @app.post("/api/viz/terminal")
    def viz_terminal(body: TerminalIn) -> dict[str, Any]:
        return terminal.run(body.dirs, body.files, body.cwd, body.line)

    @app.post("/api/viz/signature")
    def viz_signature(body: SignatureIn) -> dict[str, Any]:
        try:
            return signature.read(body.header, body.call)
        except SyntaxError as exc:
            raise HTTPException(422, "Ez a fejléc nem Python-fejléc.") from exc

    @app.post("/api/viz/grammar")
    def viz_grammar(body: GrammarIn) -> dict[str, Any]:
        return grammar.match(body.rules, body.text)

    @app.post("/api/viz/gitboard")
    def viz_gitboard(body: GitBoardIn) -> dict[str, Any]:
        return gitboard.run(body.work, body.index, [c.model_dump() for c in body.commits], body.line)

    @app.post("/api/viz/numberline")
    def viz_numberline(body: NumberLineIn) -> dict[str, Any]:
        try:
            return numberline.fits(body.test, body.first, body.last)
        except ValueError as exc:
            raise HTTPException(422, str(exc)) from exc

    @app.post("/api/viz/clocks")
    def viz_clocks(body: ClocksIn) -> dict[str, Any]:
        try:
            return clocks.frames(body.start, body.every, body.count, body.zones)
        except ValueError as exc:
            raise HTTPException(422, str(exc)) from exc

    @app.post("/api/events")
    def event(request: Request, body: EventIn) -> dict[str, str]:
        if body.kind not in KINDS:
            raise HTTPException(422, f"unknown event kind {body.kind}")
        me(request).add_event(body.chapter, body.item, body.kind, body.payload)
        return {"status": "ok"}

    @app.put("/api/code")
    def save_code(request: Request, body: SaveCodeIn) -> dict[str, str]:
        me(request).save_code(body.chapter, body.item, body.source)
        return {"status": "ok"}

    @app.put("/api/position")
    def save_position(request: Request, body: PositionIn) -> dict[str, str]:
        me(request).save_position(body.chapter, body.anchor)
        return {"status": "ok"}

    @app.get("/api/search")
    def search(request: Request, q: str = Query(max_length=200)) -> dict[str, Any]:
        """The chapters, the glossary and the learner's own notes; never a hint or a solution (ADR 0023)."""
        return searcher.find(q, me(request).notes())

    @app.get("/api/notes")
    def notes(request: Request, chapter: str | None = None) -> dict[str, Any]:
        """The notes along the learning path. Without a chapter: all, and the same as Markdown to take along."""
        rows = me(request).notes(chapter)
        if chapter is not None:
            return {"notes": rows}
        path = library.reg.path
        rows.sort(key=lambda n: (path.index(n["chapter"]) if n["chapter"] in path else len(path), n["chapter"]))
        names = {c.id: c.hu for c in library.reg.chapters}
        for n in rows:
            n["number"] = library.reg.number(n["chapter"])
            n["chapter_hu"] = names.get(n["chapter"], n["chapter"])
        return {"notes": rows, "text": notes_text(rows)}

    @app.post("/api/notes")
    def add_note(request: Request, body: NoteIn) -> dict[str, Any]:
        if body.chapter not in library.sources():
            raise HTTPException(404, f"no chapter {body.chapter}")
        try:
            return me(request).add_note(body.chapter, body.section, body.title, body.quote, body.nth, body.text)
        except ValueError as exc:
            raise HTTPException(422, str(exc)) from exc

    @app.put("/api/notes/{note}")
    def edit_note(request: Request, note: int, body: NoteTextIn) -> dict[str, Any]:
        try:
            row = me(request).edit_note(note, body.text)
        except ValueError as exc:
            raise HTTPException(422, str(exc)) from exc
        if row is None:
            raise HTTPException(404, "nincs ilyen jegyzet")
        return row

    @app.delete("/api/notes/{note}")
    def delete_note(request: Request, note: int) -> dict[str, str]:
        if not me(request).delete_note(note):
            raise HTTPException(404, "nincs ilyen jegyzet")
        return {"status": "ok"}

    @app.get("/api/feedback")
    def feedback_all(request: Request) -> dict[str, Any]:
        """Every section the learner assessed, and the same as plain text to copy and share."""
        rows = me(request).feedback()
        hashes: dict[str, str | None] = {}
        for r in rows:
            if r["chapter"] not in hashes:
                src = library.sources().get(r["chapter"])
                hashes[r["chapter"]] = registry.content_hash(src.dir) if src else None
            r["outdated"] = hashes[r["chapter"]] not in (None, r["content_hash"])
        return {"sections": rows, "text": feedback_text(rows, library)}

    @app.get("/api/feedback/{cid}")
    def feedback_of(request: Request, cid: str) -> dict[str, Any]:
        src = library.sources().get(cid)
        if src is None:
            raise HTTPException(404, f"no chapter {cid}")
        current = registry.content_hash(src.dir)
        rows = me(request).feedback(cid)
        for r in rows:
            r["outdated"] = r["content_hash"] != current
        return {"sections": {r["section"]: r for r in rows}}

    @app.put("/api/feedback")
    def save_feedback(request: Request, body: FeedbackIn) -> dict[str, Any]:
        src = library.sources().get(body.chapter)
        if src is None:
            raise HTTPException(404, f"no chapter {body.chapter}")
        try:
            row = me(request).save_feedback(
                body.chapter,
                body.section,
                body.title,
                registry.content_hash(src.dir),
                body.clarity,
                body.difficulty,
                body.problems,
                body.note,
            )
        except ValueError as exc:
            raise HTTPException(422, str(exc)) from exc
        return {**row, "outdated": False}

    @app.get("/api/assessment/{cid}")
    def assessment(request: Request, cid: str) -> dict[str, Any]:
        found = Coach(library, me(request)).chapter(cid)
        if found is None:
            raise HTTPException(404, f"no chapter {cid}")
        result: dict[str, Any] = found["assessment"]
        return result

    @app.post("/api/tests/{cid}/{phase}")
    def take_test(request: Request, cid: str, phase: str, body: TestIn) -> dict[str, Any]:
        """Grades a pre- or post-test on the server, from the chapter's own answer key."""
        if phase not in ("pre", "post"):
            raise HTTPException(404, "phase is pre or post")
        data = library.chapter(cid)
        if data is None:
            raise HTTPException(404, f"no chapter {cid}")
        pool = {i.id: i for i in assess.test_items(assess.items(data["body"]))}
        unknown = sorted(set(body.answers) - set(pool))
        if unknown or set(body.answers) != set(pool):
            raise HTTPException(422, f"answer every test question once (unknown: {unknown})")
        results = {}
        for iid, choice in body.answers.items():
            correct = assess.grade(pool[iid], choice)
            me(request).add_event(cid, iid, f"{phase}test", {"choice": choice, "correct": correct})
            results[iid] = correct
        return {"phase": phase, "right": sum(results.values()), "total": len(results), "results": results}

    @app.get("/api/backups")
    def backups(request: Request) -> dict[str, Any]:
        db_path = profiles.db(profile_id(request))
        return {"backups": backup.list_backups(db_path), "folder": str(backup.folder(db_path))}

    @app.post("/api/backups")
    def make_backup(request: Request) -> dict[str, Any]:
        db_path = profiles.db(profile_id(request))
        try:
            return backup.create(db_path, "manual")
        except backup.BackupError as exc:
            raise HTTPException(409, str(exc)) from exc

    @app.post("/api/backups/{name}/restore")
    def restore_backup(request: Request, name: str) -> dict[str, Any]:
        db_path = profiles.db(profile_id(request))
        try:
            return backup.restore(db_path, name)
        except backup.BackupError as exc:
            raise HTTPException(422, str(exc)) from exc

    @app.get("/api/export/{cid}.docx")
    def export_docx(cid: str) -> Response:
        from stacklab.export.docx import export_chapter

        data = library.chapter(cid)
        if data is None:
            raise HTTPException(404, f"no chapter {cid}")
        src = library.sources()[cid]
        blob = export_chapter(data, src.dir)
        return Response(
            blob,
            media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            headers={"Content-Disposition": f'attachment; filename="{cid}.docx"'},
        )

    @app.get("/api/docs")
    def docs_status() -> dict[str, Any]:
        """The offline copy of the Python documentation: is it here, or on its way (ADR 0027)?"""
        return shelf.status()

    @app.post("/api/docs")
    def docs_download() -> dict[str, Any]:
        shelf.start()
        return shelf.status()

    @app.delete("/api/docs")
    def docs_remove() -> dict[str, Any]:
        try:
            shelf.remove()
        except ShelfError as exc:
            raise HTTPException(409, str(exc)) from exc
        return shelf.status()

    @app.get(PAGES + "{name:path}")
    def docs_page(name: str) -> Response:
        found = shelf.page(name or "index.html")
        if found is None:
            raise HTTPException(404, f"Ez az oldal nincs meg a letöltött Python {DOCS} dokumentációban.")
        # the search of the pages reads other pages for its summaries; they are public, and only they carry this header
        return Response(found[0], media_type=found[1], headers={"Access-Control-Allow-Origin": "*"})

    if web_dist is not None and (web_dist / "index.html").is_file():

        @app.get("/{rel:path}", response_model=None)
        def web(rel: str) -> Response:
            if rel.startswith("api/"):
                raise HTTPException(404, "no such API route")
            target = (web_dist / rel).resolve()
            if rel and target.is_relative_to(web_dist.resolve()) and target.is_file():
                return FileResponse(target)
            # read on every request: a rebuild renames the hashed assets the page links to
            index = (web_dist / "index.html").read_text(encoding="utf-8").replace(TOKEN_PLACEHOLDER, token)
            return HTMLResponse(index)  # client-side routes

    return app


def _there[T](found: T | None) -> T:
    if found is None:
        raise HTTPException(404, "no such task")
    return found


def answer[T](action: Callable[[], T]) -> T:
    """Run a profile action; what it refuses is the learner's message, not a server error."""
    try:
        return action()
    except ProfileError as exc:
        raise HTTPException(422, str(exc)) from exc


def failed_checks(result: dict[str, Any]) -> list[str]:
    """What the learner's list of mistakes says about a failed check: the titles, or the error that stopped it."""
    if result.get("load_error"):
        return [str(result["load_error"].get("type"))]
    return [str(c.get("title", ""))[:200] for c in result["checks"] if not c["passed"]][:5]


def notes_text(rows: list[dict[str, Any]]) -> str:
    """The notes as Markdown: chapter, section, the marked text as a quotation, then the learner's words."""
    lines: list[str] = []
    chapter = section = None
    for n in rows:
        if n["chapter"] != chapter:
            chapter, section = n["chapter"], None
            lines += [f"# {n['number']}. {n['chapter_hu']}" if n["number"] else f"# {n['chapter_hu']}", ""]
        if n["section"] != section:
            section = n["section"]
            lines += [f"## {n['title']}", ""]
        for part in ([f"> {line}" for line in n["quote"].splitlines()], n["text"].splitlines()):
            if part:
                lines += [*part, ""]
    return "\n".join(lines)


def feedback_text(rows: list[dict[str, Any]], library: Library) -> str:
    """The learner's assessments as plain text, chapter by chapter, to paste into a message."""
    if not rows:
        return ""
    lines = ["StackLab: a saját értékeléseim", ""]
    chapter = None
    for r in rows:
        if r["chapter"] != chapter:
            chapter = r["chapter"]
            src = library.sources().get(chapter)
            num = library.reg.number(chapter)
            name = src.chapter.hu if src else chapter
            lines += ["", f"{num}. {name} ({chapter})" if num else f"{name} ({chapter})"]
        parts = [p for p in (CLARITY.get(r["clarity"] or ""), DIFFICULTY.get(r["difficulty"] or "")) if p]
        if r["problems"]:
            parts.append("gond: " + ", ".join(PROBLEMS[p] for p in r["problems"]))
        head = f"- {r['title']}: " + ("; ".join(parts) if parts else "megjegyzés")
        if r.get("outdated"):
            head += " (a fejezet azóta változott)"
        lines.append(head)
        if r["note"]:
            lines += [f"  {line}" for line in r["note"].splitlines()]
    return "\n".join(lines).replace("\n\n\n", "\n\n").strip() + "\n"
