"""Data for the figures in the chapters. The page draws; what it draws is computed here (ADR 0034)."""

from __future__ import annotations

from typing import Annotated, Any, Literal

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from stacklab.server.context import refused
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

router = APIRouter()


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


@router.post("/api/viz/sampling")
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


@router.post("/api/viz/tokenizer")
def viz_tokenizer(body: TokenizerIn) -> dict[str, Any]:
    result = tokenizer.train(body.corpus, body.merges)
    if body.word:
        result["encoded"] = tokenizer.encode(body.word, result["merges"])
    return result


@router.post("/api/viz/jsonscan")
def viz_jsonscan(body: JsonScanIn) -> dict[str, Any]:
    return jsonscan.scan(body.text)


@router.post("/api/viz/bits")
def viz_bits(body: BitsIn) -> dict[str, Any]:
    return bits.read(body.value, body.width, body.mask, body.op)


@router.post("/api/viz/encoding")
def viz_encoding(body: EncodingIn) -> dict[str, Any]:
    return encoding.show(body.text, body.write, body.read)


@router.post("/api/viz/nextword")
def viz_nextword(body: NextWordIn) -> dict[str, Any]:
    return nextword.show(body.text, body.path, body.context)


@router.post("/api/viz/terminal")
def viz_terminal(body: TerminalIn) -> dict[str, Any]:
    return terminal.run(body.dirs, body.files, body.cwd, body.line)


@router.post("/api/viz/signature")
def viz_signature(body: SignatureIn) -> dict[str, Any]:
    try:
        return signature.read(body.header, body.call)
    except SyntaxError as exc:
        raise HTTPException(422, "Ez a fejléc nem Python-fejléc.") from exc


@router.post("/api/viz/grammar")
def viz_grammar(body: GrammarIn) -> dict[str, Any]:
    return grammar.match(body.rules, body.text)


@router.post("/api/viz/gitboard")
def viz_gitboard(body: GitBoardIn) -> dict[str, Any]:
    return gitboard.run(body.work, body.index, [c.model_dump() for c in body.commits], body.line)


@router.post("/api/viz/numberline")
def viz_numberline(body: NumberLineIn) -> dict[str, Any]:
    return refused(lambda: numberline.fits(body.test, body.first, body.last), ValueError)


@router.post("/api/viz/clocks")
def viz_clocks(body: ClocksIn) -> dict[str, Any]:
    return refused(lambda: clocks.frames(body.start, body.every, body.count, body.zones), ValueError)
