"""FastAPI application. Bound to 127.0.0.1 only (requirements, ADR 0004).

Two guards stop other web pages from using the code runner through the
learner's browser:

- the Host header must be the loopback address the server listens on
  (protects against DNS rebinding);
- every API call must carry the token that the server generated at start
  and wrote into the page it served (a cross-site page cannot read it).
"""

from __future__ import annotations

import secrets
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse
from pydantic import BaseModel, Field

from stacklab import assess, backup, registry
from stacklab.config import Config
from stacklab.lab import checks, errors, sandbox, trace
from stacklab.server.content import Library
from stacklab.store import CLARITY, DB_NAME, DIFFICULTY, KINDS, NOTE_MAX, PROBLEMS, Store
from stacklab.viz import jsonscan, sampling, tokenizer

TOKEN_HEADER = "x-stacklab-token"  # noqa: S105 - a header name, not a secret
TOKEN_PLACEHOLDER = "__STACKLAB_TOKEN__"  # noqa: S105 - replaced by the per-start token
MAX_CODE = 50_000
LINKABLE = ("/api/assets/", "/api/export/")


class RunIn(BaseModel):
    code: str = Field(max_length=MAX_CODE)
    stdin: str = Field(default="", max_length=10_000)
    chapter: str | None = None
    data: str | None = Field(default=None, max_length=500)  # the example's data= parameter


class CodeIn(BaseModel):
    code: str = Field(max_length=MAX_CODE)
    data: str | None = Field(default=None, max_length=500)
    stdin: str = Field(default="", max_length=10_000)


class EventIn(BaseModel):
    chapter: str = Field(max_length=20)
    item: str = Field(max_length=80)
    kind: str
    payload: dict[str, Any] = Field(default_factory=dict)


class TestIn(BaseModel):
    answers: dict[str, list[int]] = Field(max_length=100)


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


class SamplingIn(BaseModel):
    tokens: list[str] = Field(min_length=1, max_length=20)
    logits: list[float] = Field(min_length=1, max_length=20)
    temperature: float = Field(default=1.0, ge=0, le=5)
    top_k: int | None = Field(default=0, ge=0, le=20)  # 0 or null: no top-k filter
    top_p: float = Field(default=1.0, gt=0, le=1)
    seed: int = Field(default=0, ge=0, le=10**9)
    draws: int = Field(default=20, ge=1, le=200)


class JsonScanIn(BaseModel):
    text: str = Field(max_length=4000)


class TokenizerIn(BaseModel):
    corpus: str = Field(min_length=1, max_length=2000)
    merges: int = Field(default=10, ge=0, le=60)
    word: str = Field(default="", max_length=60)


def create_app(root: Path, config: Config, web_dist: Path | None, port: int, token: str | None = None) -> FastAPI:
    token = token or secrets.token_urlsafe(24)
    library = Library.load(root, config)
    userdata = config.userdata or (root.parent / "userdata")
    db_path = userdata / DB_NAME
    store = Store(db_path)
    try:
        backup.auto(db_path)  # one copy a day at start-up, so a bad day can be undone
    except (backup.BackupError, OSError) as exc:
        print(f"StackLab: automatic backup skipped: {exc}")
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
        return response

    @app.get("/api/library")
    def library_overview() -> dict[str, Any]:
        library.reg = Library.load(root, config).reg  # pick up registry edits without a restart
        return {**library.overview(), "summary": store.summary()}

    @app.get("/api/chapters/{cid}")
    def chapter(cid: str) -> dict[str, Any]:
        data = library.chapter(cid)
        if data is None:
            raise HTTPException(404, f"no chapter {cid}")
        data["progress"] = store.progress(cid)
        thread = data["path"]["thread"]
        if thread and thread["previous"]:
            # the learner continues their own program from the previous chapter, if they wrote one
            own = store.progress(thread["previous"])["code"].get(thread["item"])
            thread["own_start"] = own
        return data

    @app.get("/api/assets/{cid}/{rel:path}")
    def asset(cid: str, rel: str) -> FileResponse:
        path = library.asset(cid, rel)
        if path is None:
            raise HTTPException(404, "no such asset")
        return FileResponse(path)

    def data_files(cid: str | None, spec: str | None) -> dict[str, str]:
        if not spec:
            return {}
        src = library.sources().get(cid or "")
        if src is None:
            raise HTTPException(404, f"no chapter {cid}")
        try:
            return sandbox.chapter_data(src.dir, spec)
        except ValueError as exc:
            raise HTTPException(422, str(exc)) from exc

    @app.post("/api/run")
    def run(body: RunIn) -> dict[str, Any]:
        r = sandbox.run_code(body.code, timeout=5.0, stdin=body.stdin, data=data_files(body.chapter, body.data))
        explanation = errors.explain_type("Timeout") if r.timed_out else errors.explain_stderr(r.stderr)
        return {
            "exit_code": r.exit_code,
            "timed_out": r.timed_out,
            "stdout": r.stdout,
            "stderr": r.stderr.replace(str(Path.cwd()), "."),
            "seconds": round(r.seconds, 3),
            "explanation": explanation,
        }

    @app.post("/api/trace")
    def trace_code(body: CodeIn) -> dict[str, Any]:
        return trace.trace(body.code, stdin=body.stdin)

    @app.post("/api/check/{cid}/{exercise}")
    def check(cid: str, exercise: str, body: CodeIn) -> dict[str, Any]:
        source = library.check_source(cid, exercise)
        if source is None:
            raise HTTPException(404, f"no automatic check for {cid}/{exercise}")
        result = checks.run_checks(source, body.code, data=data_files(cid, body.data))
        store.add_event(cid, exercise, "check", {"passed": result["passed"]})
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

    @app.post("/api/events")
    def event(body: EventIn) -> dict[str, str]:
        if body.kind not in KINDS:
            raise HTTPException(422, f"unknown event kind {body.kind}")
        store.add_event(body.chapter, body.item, body.kind, body.payload)
        return {"status": "ok"}

    @app.put("/api/code")
    def save_code(body: SaveCodeIn) -> dict[str, str]:
        store.save_code(body.chapter, body.item, body.source)
        return {"status": "ok"}

    @app.put("/api/position")
    def save_position(body: PositionIn) -> dict[str, str]:
        store.save_position(body.chapter, body.anchor)
        return {"status": "ok"}

    @app.get("/api/feedback")
    def feedback_all() -> dict[str, Any]:
        """Every section the learner assessed, and the same as plain text to copy and share."""
        rows = store.feedback()
        hashes: dict[str, str | None] = {}
        for r in rows:
            if r["chapter"] not in hashes:
                src = library.sources().get(r["chapter"])
                hashes[r["chapter"]] = registry.content_hash(src.dir) if src else None
            r["outdated"] = hashes[r["chapter"]] not in (None, r["content_hash"])
        return {"sections": rows, "text": feedback_text(rows, library)}

    @app.get("/api/feedback/{cid}")
    def feedback_of(cid: str) -> dict[str, Any]:
        src = library.sources().get(cid)
        if src is None:
            raise HTTPException(404, f"no chapter {cid}")
        current = registry.content_hash(src.dir)
        rows = store.feedback(cid)
        for r in rows:
            r["outdated"] = r["content_hash"] != current
        return {"sections": {r["section"]: r for r in rows}}

    @app.put("/api/feedback")
    def save_feedback(body: FeedbackIn) -> dict[str, Any]:
        src = library.sources().get(body.chapter)
        if src is None:
            raise HTTPException(404, f"no chapter {body.chapter}")
        try:
            row = store.save_feedback(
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
    def assessment(cid: str) -> dict[str, Any]:
        data = library.chapter(cid)
        if data is None:
            raise HTTPException(404, f"no chapter {cid}")
        feedback = {f["section"]: f for f in store.feedback(cid)}
        return assess.assessment(data, assess.parse_events(store.events(cid)), feedback)

    @app.post("/api/tests/{cid}/{phase}")
    def take_test(cid: str, phase: str, body: TestIn) -> dict[str, Any]:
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
            store.add_event(cid, iid, f"{phase}test", {"choice": choice, "correct": correct})
            results[iid] = correct
        return {"phase": phase, "right": sum(results.values()), "total": len(results), "results": results}

    @app.get("/api/backups")
    def backups() -> dict[str, Any]:
        return {"backups": backup.list_backups(db_path), "folder": str(backup.folder(db_path))}

    @app.post("/api/backups")
    def make_backup() -> dict[str, Any]:
        try:
            return backup.create(db_path, "manual")
        except backup.BackupError as exc:
            raise HTTPException(409, str(exc)) from exc

    @app.post("/api/backups/{name}/restore")
    def restore_backup(name: str) -> dict[str, Any]:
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
            num = library.reg.number(chapter) if chapter in library.reg.path else None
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
