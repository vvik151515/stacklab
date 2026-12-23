"""Validate parsed chapters against the content contract (docs/authoring/content-format.md)."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from stacklab import registry
from stacklab.core import coderef, compare, files, knobs, returning, standard, syllabus
from stacklab.core.loader import ChapterSource
from stacklab.core.names import EXAMPLE_LINK, TASK_LINK, names
from stacklab.core.parse import DIRECTIVES, NEEDS_FOR, NO_ID, Node, ParsedChapter, parse_chapter
from stacklab.lab import table

CASE_ID_RE = re.compile(r"^C\d{3}$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
STUB_RE = re.compile(r"\b(TODO|TBD|FIXME)\b|lorem ipsum", re.I)
CHAPTER_REF_RE = re.compile(r"\b(\d+)\. fejezet")  # "13. fejezet", "3. fejezetben"
CHAPTER_LINK = "chapter:"
REQUIRED_META = ("id", "title", "title_en")


@dataclass
class ContentProblem:
    severity: str  # "error" | "warning"
    chapter: str
    line: int | None
    message: str

    def __str__(self) -> str:
        where = f"{self.chapter}:{self.line}" if self.line else self.chapter
        return f"{self.severity}: {where}: {self.message}"


@dataclass
class Context:
    repo_root: Path
    casebook: Path | None = None  # folder with curated case records (C001-*.md)
    registry: registry.Registry | None = None
    repos: dict[str, Path] = field(default_factory=dict)

    def repo_root_for(self, name: str) -> Path | None:
        return self.repo_root if name == "stacklab" else self.repos.get(name)


def validate_source(src: ChapterSource, ctx: Context) -> list[ContentProblem]:
    cid = src.chapter.id
    if not src.file.is_file():
        return [ContentProblem("error", cid, None, "chapter folder has no chapter.md")]
    parsed = parse_chapter(src.file.read_text(encoding="utf-8"))
    return validate_chapter(parsed, cid, src.dir, ctx, src.chapter)


def validate_chapter(
    parsed: ParsedChapter, cid: str, chapter_dir: Path, ctx: Context, chapter: registry.Chapter | None = None
) -> list[ContentProblem]:
    problems: list[ContentProblem] = []

    def add(sev: str, line: int | None, msg: str) -> None:
        problems.append(ContentProblem(sev, cid, line, msg))

    _check_meta(parsed, cid, add)
    nodes = parsed.body.walk()
    if not any(n.type == "heading" for n in nodes) or not any(n.type == "text" and n.text for n in nodes):
        add("error", None, "chapter has no heading or no text")

    claims = load_claims(chapter_dir, add)
    glossary = load_glossary(chapter_dir.parent)
    seen_ids: dict[str, int | None] = {}
    used_claims: set[str] = set()
    glossary_warned = False
    line: int | None = None
    for n in nodes:
        line = n.line or line  # inline nodes inherit the enclosing block's line
        if n.type == "raw_html":
            add("error", line, "raw HTML is not allowed; use Markdown or a directive")
        elif n.type == "text" and n.text and STUB_RE.search(n.text):
            add("error", line, f"placeholder text: {STUB_RE.search(n.text).group(0)!r}")  # type: ignore[union-attr]
        elif n.type == "directive":
            _check_directive(n, ctx, chapter_dir, claims, seen_ids, used_claims, add)
        elif n.type == "code":
            _check_code(n, add)
        elif n.type == "term":
            term = n.attrs["term"]
            if glossary is None:
                if not glossary_warned:
                    add("warning", line, "pack has no glossary.yaml; [[terms]] are not checked")
                    glossary_warned = True
            elif term not in glossary:
                add("error", line, f"unknown glossary term [[{term}]]")
        elif n.type in ("image", "link"):
            _check_local_target(n, chapter_dir, line, add)
    _check_chapter_references(parsed.body, ctx.registry, add)
    _check_item_references(parsed.body, add)
    if ctx.registry is not None:
        packs = {p: ctx.repo_root / "content" / "packs" / p for p in ctx.registry.packs}
        for at, message in returning.problems(
            nodes, cid, ctx.registry, packs | {chapter_dir.parent.name: chapter_dir.parent}
        ):
            add("error", at, message)
    _check_outputs(nodes, add)
    _check_trace_tables(nodes, add)
    _check_comparisons(nodes, add)
    _check_sections(parsed.body, add)
    for unused in sorted(set(claims or {}) - used_claims):
        add("warning", None, f"claims.yaml entry {unused!r} is not used in the chapter")
    _check_standard(parsed, chapter, chapter_dir, ctx, glossary, claims, add)
    return problems


def example_ids(nodes: list[Node]) -> set[str]:
    return {
        n.attrs["params"]["id"]
        for n in nodes
        if n.type == "code" and n.attrs["lang"] == "python" and n.attrs["params"].get("id")
    }


def _check_outputs(nodes: list[Node], add: Any) -> None:
    """```output for=ID``` holds the expected output of example ID, ```stdin for=ID``` what it
    reads with input() (both used by `stacklab qa run`)."""
    ids = example_ids(nodes)
    tasks = {
        str(n.attrs["params"].get("id")) for n in nodes if n.type == "directive" and n.attrs["name"] in files.TASKS
    }
    for line, text in files.problems(nodes, ids | tasks, ids):
        add("error", line, text)
    seen: set[tuple[str, str]] = set()
    for n in nodes:
        lang = n.attrs.get("lang") if n.type == "code" else None
        if lang in ("output", "stdin"):
            target = n.attrs["params"].get("for")
            if not target:
                add("error", n.line, f"{lang} block needs for=<example id>")
            elif target not in ids:
                add("error", n.line, f"{lang} for={target}: no python example with that id")
            elif (lang, target) in seen:
                add("error", n.line, f"{lang} for={target}: more than one {lang} block")
            else:
                seen.add((lang, target))
        if n.type == "code" and n.attrs["lang"] == "python":
            expect = n.attrs["params"].get("expect")
            if expect not in (None, "ok", "error"):
                add("error", n.line, "expect= must be ok or error")
            if vary := n.attrs["params"].get("vary"):
                try:
                    for knob in knobs.parse(vary):
                        knobs.with_value(n.text or "", knob.name, knob.samples()[0])
                except (ValueError, SyntaxError) as exc:
                    add("error", n.line, f"vary=: {exc}")


def _check_trace_tables(nodes: list[Node], add: Any) -> None:
    """``:::trace for=ex2 watch="i, osszeg" line=5``; whether the values can be asked is checked by `qa run`."""
    code = {n.attrs["params"].get("id"): n.text or "" for n in nodes if n.type == "code"}
    for n in nodes:
        if n.type == "directive" and n.attrs["name"] == "trace":
            target = n.attrs["params"].get("for")
            if target not in example_ids(nodes):
                add("error", n.line, f":::trace for={target}: no python example with that id")
                continue
            try:
                table.parse(n.attrs["params"], code[target])
            except ValueError as exc:
                add("error", n.line, f":::trace {exc}")


def _check_comparisons(nodes: list[Node], add: Any) -> None:
    """``:::compare of="ex1 ex2"``: two examples with the same output, and a reason for every viewpoint."""
    for n in nodes:
        if n.type == "directive" and n.attrs["name"] == "compare":
            try:
                wrong = compare.problem(compare.parse(n), nodes)
            except ValueError as exc:
                wrong = str(exc)
            if wrong:
                add("error", n.line, f":::compare {wrong}")


def _check_sections(body: Node, add: Any) -> None:
    """Every heading has something under it, and no two sections share a name. A paste can leave a heading twice,
    and then the table of contents shows a section that is empty."""
    seen: set[str] = set()
    for n, after in zip(body.children, [*body.children[1:], None], strict=True):
        if n.type != "heading":
            continue
        name = "".join(x.text or "" for x in n.walk()).strip()
        if name in seen:
            add("error", n.line, f"a second section is called {name!r}")
        seen.add(name)
        if after is None or (after.type == "heading" and after.attrs["level"] <= n.attrs["level"]):
            add("error", n.line, f"section {name!r} is empty")


def _check_standard(
    parsed: ParsedChapter,
    chapter: registry.Chapter | None,
    chapter_dir: Path,
    ctx: Context,
    glossary: dict[str, Any] | None,
    claims: dict[str, Any] | None,
    add: Any,
) -> None:
    level = parsed.meta.get("standard")
    if level is None:
        return
    if level not in (1, 2):
        add("error", 1, f"unknown chapter standard {level!r}; 1 and 2 exist")
        return
    if level == 1:
        add("warning", 1, "chapter standard 1 is superseded by standard 2 (ADR 0012)")
    status = parsed.meta.get("status", "draft")
    if status not in ("draft", "complete"):
        add("error", 1, "status must be draft or complete")
        return
    if chapter is None or ctx.registry is None:
        add("warning", None, "chapter standard not checked: no registry entry")
        return
    syl = syllabus.load(ctx.repo_root / "content", ctx.registry)
    rep = standard.check(parsed, chapter, ctx.registry, chapter_dir, glossary, claims, syl)
    for dim, reason in sorted(rep.exempt.items()):
        add("warning", None, f"standard: {dim} exempt: {reason}")
    for line in rep.advice:
        add("warning", None, f"advice: {line}")
    severity = "error" if status == "complete" else "warning"
    for dim, reasons in rep.unmet().items():
        for r in reasons:
            add(severity, None, f"standard [{dim}]: {r}")


def _check_meta(parsed: ParsedChapter, cid: str, add: Any) -> None:
    if parsed.meta_error:
        add("error", 1, parsed.meta_error)
        return
    for key in REQUIRED_META:
        value = parsed.meta.get(key)
        if not isinstance(value, str) or not value.strip():
            add("error", 1, f"front matter needs a non-empty {key!r}")
    if parsed.meta.get("id") not in (None, cid):
        add("error", 1, f"front matter id {parsed.meta.get('id')!r} does not match folder {cid!r}")


def _check_directive(
    n: Node,
    ctx: Context,
    chapter_dir: Path,
    claims: dict[str, Any] | None,
    seen_ids: dict[str, int | None],
    used_claims: set[str],
    add: Any,
) -> None:
    name, params, line = n.attrs["name"], n.attrs["params"], n.line
    if n.attrs.get("error"):
        add("error", line, f":::{name}: {n.attrs['error']}")
        return
    if n.attrs.get("unclosed"):
        add("error", line, f":::{name} is not closed with :::")
    if name not in DIRECTIVES:
        add("error", line, f"unknown directive :::{name}")
        return
    if name == "code-ref":
        _check_code_ref(params, ctx, line, add)
        return
    if name in NEEDS_FOR and not params.get("for"):
        add("error", line, f":::{name} needs for=")
    if name in NO_ID:
        return
    did = params.get("id")
    if not did:
        add("error", line, f":::{name} needs id=")
        return
    if name == "case":
        _check_case(did, ctx, line, add)
        return
    if did in seen_ids:
        add("error", line, f"duplicate id {did!r} (first used on line {seen_ids[did]})")
    seen_ids[did] = line
    if name == "claim":
        used_claims.add(did)
        if claims is None:
            add("error", line, f"claim {did!r} used, but the chapter has no claims.yaml")
        elif did not in claims:
            add("error", line, f"claim {did!r} is not in claims.yaml")


def _check_code_ref(params: dict[str, str], ctx: Context, line: int | None, add: Any) -> None:
    repo = params.get("repo", "stacklab")
    root = ctx.repo_root_for(repo)
    if root is None:
        add("warning", line, f"code-ref into repo {repo!r} not checked: the repo is not in the local config [repos]")
        return
    path = params.get("path")
    if not path:
        add("error", line, ":::code-ref needs path=")
        return
    try:
        snip = coderef.resolve(root, path, params.get("symbol"), params.get("lines"))
    except coderef.CodeRefError as exc:
        add("error", line, f"code-ref: {exc}")
        return
    pinned = params.get("sha256")
    if not pinned or not SHA256_RE.match(pinned):
        add("error", line, f"code-ref {path} needs sha256= (current: {snip.sha256})")
    elif pinned != snip.sha256:
        add("warning", line, f"stale code-ref {path}: the code changed since the chapter was written")


def _check_case(case_id: str, ctx: Context, line: int | None, add: Any) -> None:
    if not CASE_ID_RE.match(case_id):
        add("error", line, f"case id {case_id!r} must look like C001")
    elif ctx.casebook is None or not ctx.casebook.is_dir():
        add("warning", line, f"case {case_id} not checked: no casebook folder")
    elif not any(ctx.casebook.glob(f"{case_id}-*.md")):
        add("error", line, f"case {case_id} not found in the casebook")


def _check_code(n: Node, add: Any) -> None:
    if n.attrs.get("error"):
        add("error", n.line, f"code fence: {n.attrs['error']}")
        return
    params = n.attrs["params"]
    if n.attrs["lang"] == "terminal" and not (n.text or "").startswith("> "):
        add("error", n.line, "a terminal block starts with a command: > command")
    if n.attrs["lang"] != "python" or params.get("runnable") == "false":
        return
    if params.get("expect") == "error":
        return  # a syntax error may be the point; QA checks the message against the output block
    try:
        compile(n.text or "", "<chapter>", "exec")
    except SyntaxError as exc:
        where = (n.line or 0) + (exc.lineno or 0)
        add("error", where, f"python example does not compile: {exc.msg} (mark it runnable=false if intended)")


def _check_chapter_references(body: Node, reg: registry.Registry | None, add: Any) -> None:
    """``[13. fejezet](chapter:P9)``: a chapter is named by its number in the learning path, not by its id.

    Plain text such as "13. fejezet" is an error, because nobody would notice when the number is wrong.
    """
    if reg is None:
        return
    line: int | None = None

    def visit(n: Node) -> None:
        nonlocal line
        line = n.line or line
        href = str(n.attrs.get("href", "")) if n.type == "link" else ""
        if href.startswith(CHAPTER_LINK):
            cid = href.removeprefix(CHAPTER_LINK)
            label = "".join(x.text or "" for x in n.walk())
            m = CHAPTER_REF_RE.search(label)
            if cid not in reg.path:
                add("error", line, f"link to {cid}: no such chapter in the learning path")
            elif reg.number(cid) is None:  # an insert has no number; its title names it
                if m:
                    add("error", line, f"{cid} is an insert without a number, not chapter {m.group(1)}")
            elif not m:
                add(
                    "error",
                    line,
                    f"link to {cid}: the text must name the chapter, such as '{reg.number(cid)}. fejezet'",
                )
            elif int(m.group(1)) != reg.number(cid):
                add("error", line, f"{cid} is chapter {reg.number(cid)} of the learning path, not {m.group(1)}")
            return
        if n.type == "text" and (m := CHAPTER_REF_RE.search(n.text or "")):
            add("error", line, f"{m.group(0)!r} must be a link that names the chapter: [{m.group(0)}](chapter:<id>)")
        for child in n.children:
            visit(child)

    visit(body)


def _check_item_references(body: Node, add: Any) -> None:
    """``[4. példa](example:ex4)``, ``[2. feladat](task:gy-port)``: an internal id never stands in the text."""
    known = names(body.walk())
    line: int | None = None
    for n in body.walk():
        line = n.line or line
        href = str(n.attrs.get("href", "")) if n.type == "link" else ""
        if href.startswith((EXAMPLE_LINK, TASK_LINK)):
            target = href.partition(":")[2]
            label = "".join(x.text or "" for x in n.walk())
            if target not in known:
                add("error", line, f"link to {target}: no such example or task in this chapter")
            elif not label.startswith(known[target][:-1]):  # "4. példa", "4. példában"
                add("error", line, f"{target} is the {known[target]!r} of this chapter, not {label!r}")
        elif n.type == "inline_code" and n.text in known:
            word = EXAMPLE_LINK if known[n.text].endswith("példa") else TASK_LINK
            add("error", line, f"{n.text} is an internal id: write [{known[n.text]}]({word}{n.text})")


def _check_local_target(n: Node, chapter_dir: Path, line: int | None, add: Any) -> None:
    target = n.attrs.get("href") if n.type == "link" else n.attrs.get("src")
    if not target or re.match(r"^[a-z][a-z0-9+.-]*:|^#", target):
        return
    path = target.split("#", 1)[0]
    if path and not (chapter_dir / path).exists():
        add("error", line, f"{n.type} target not found: {path}")


def load_claims(chapter_dir: Path, add: Any) -> dict[str, Any] | None:
    f = chapter_dir / "claims.yaml"
    if not f.is_file():
        return None
    data = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
    items = data.get("claims", []) if isinstance(data, dict) else None
    if not isinstance(items, list):
        add("error", None, "claims.yaml needs a top-level 'claims' list")
        return {}
    out: dict[str, Any] = {}
    for item in items:
        if not isinstance(item, dict) or not isinstance(item.get("id"), str):
            add("error", None, "every claims.yaml entry needs an id")
            continue
        out[item["id"]] = item
    return out


def load_glossary(pack_dir: Path) -> dict[str, Any] | None:
    f = pack_dir / "glossary.yaml"
    if not f.is_file():
        return None
    data = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
    terms = data.get("terms", {}) if isinstance(data, dict) else {}
    return terms if isinstance(terms, dict) else {}
