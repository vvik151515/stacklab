"""`stacklab sources check`: is each quoted excerpt really on the page it cites, in the section it cites?

The QA run compares an excerpt with documentation installed on this machine,
or checks only that its stored hash is intact. This command goes to the live
page. It is for the maintainer: learning never needs the network, and neither
the gate nor the QA run calls it. The outcome is recorded in
``qa/sources.json`` with its date, so a reader can see when the page was last
compared.

Whether the excerpt supports the claim is a question of meaning. No program
decides it, and this one does not pretend to.
"""

from __future__ import annotations

import hashlib
import json
import re
import unicodedata
import urllib.error
import urllib.request
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import UTC, datetime
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

FILE = "sources.json"
AGENT = "Mozilla/5.0 (compatible; documentation-link-check)"  # names no person and no project
MAX_PAGE = 20_000_000

IN_SECTION, ON_PAGE, MISSING, DOCSTRING, NO_ANCHOR, UNREACHABLE = (
    "in-section",
    "on-page",
    "missing",
    "docstring",
    "no-anchor",
    "unreachable",
)
GOOD = frozenset({IN_SECTION, DOCSTRING})
MEANING = {
    IN_SECTION: "found in the cited section",
    ON_PAGE: "on the page, but outside the cited section",
    MISSING: "NOT on the page",
    DOCSTRING: "quoted from the installed docstring; the cited section exists",
    NO_ANCHOR: "the cited section does not exist on the page",
    UNREACHABLE: "the page could not be read",
}


def squash(text: str) -> str:
    """Letters, digits and signs only: spaces, quotes and markup differ between a page and its plain-text form."""
    text = unicodedata.normalize("NFKC", text).lower()
    return re.sub(r"[\s\"'`*_“”‘’„«»¶|\u00ad\u200b\\]+", "", text)


class _Page(HTMLParser):
    """The page's text, and where in it each section starts and ends."""

    VOID = frozenset(
        ["area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"]
    )
    HEADINGS = frozenset({"h1", "h2", "h3", "h4", "h5", "h6"})

    def __init__(self) -> None:
        super().__init__()
        self.parts: list[str] = []
        self.length = 0
        self.skip = 0
        self.stack: list[tuple[str, str | None, int]] = []
        self.spans: dict[str, tuple[int, int]] = {}
        self.headings: list[tuple[int, int]] = []  # (position, level)
        self.heading_ids: dict[str, tuple[int, int]] = {}

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        anchor = values.get("id") or (values.get("name") if tag == "a" else None)
        if tag in ("script", "style"):
            self.skip += 1
        if tag in self.HEADINGS:
            level = int(tag[1])
            self.headings.append((self.length, level))
        if anchor:
            inside = next((int(t[1]) for t, _, _ in reversed(self.stack) if t in self.HEADINGS), None)
            level_here = int(tag[1]) if tag in self.HEADINGS else inside
            if level_here is not None:
                self.heading_ids[anchor] = (self.length, level_here)
            self.spans.setdefault(anchor, (self.length, self.length))
        if tag not in self.VOID:
            self.stack.append((tag, anchor, self.length))

    def handle_endtag(self, tag: str) -> None:
        if tag in ("script", "style") and self.skip:
            self.skip -= 1
        if not any(t == tag for t, _, _ in self.stack):
            return
        while self.stack:
            name, anchor, start = self.stack.pop()
            if anchor:
                self.spans[anchor] = (start, self.length)
            if name == tag:
                return

    def handle_data(self, data: str) -> None:
        if not self.skip:
            piece = squash(data)
            self.parts.append(piece)
            self.length += len(piece)

    def _next_mark(self, anchor: str, start: int, last: int) -> int:
        """Where the next anchor of the same kind starts: ``section-2.4`` after ``section-2.3``, not a part of it.

        Without one, the next heading ends the section.
        """
        kind = re.match(r"[A-Za-z_-]+", anchor)
        if kind and kind.end() < len(anchor):
            family = re.compile(re.escape(kind.group()) + r"\d")
            after = [p for a, (p, _) in self.spans.items() if family.match(a) and not a.startswith(f"{anchor}.")]
            return min((p for p in after if p > start), default=last)
        return next((p for p, _ in self.headings if p > start), last)

    def section(self, anchor: str) -> str | None:
        """The text under an anchor: its element, or for a heading everything up to the next one of its rank."""
        if anchor not in self.spans:
            return None
        text = "".join(self.parts)
        start, end = self.spans[anchor]
        if anchor in self.heading_ids:
            start, level = self.heading_ids[anchor]
            end = next((p for p, lv in self.headings if p > start and lv <= level), len(text))
        elif end - start < 200:  # an empty or short target marks the place where the section starts
            end = self._next_mark(anchor, start, len(text))
        return text[start:end]


def judge(page: str, is_html: bool, anchor: str, excerpt: str, docstring: bool) -> str:
    """Where the excerpt is on the page. An excerpt may leave out a part, marked with "..." or "…"."""
    wanted = [w for w in (squash(p) for p in re.split(r"\.\.\.|…|\[…\]", excerpt)) if w]

    def has(text: str) -> bool:
        at = 0
        for w in wanted:
            at = text.find(w, at)
            if at < 0:
                return False
            at += len(w)
        return bool(wanted)

    if not is_html:
        return IN_SECTION if has(squash(page)) else MISSING
    doc = _Page()
    doc.feed(page)
    doc.close()
    section = doc.section(anchor) if anchor else "".join(doc.parts)
    if section is None:
        return NO_ANCHOR
    if has(section):
        return IN_SECTION
    if docstring:
        return DOCSTRING
    return ON_PAGE if has("".join(doc.parts)) else MISSING


@dataclass(frozen=True)
class Fetched:
    text: str | None
    html: bool = True
    error: str = ""


def fetch(url: str, timeout: float = 25.0) -> Fetched:
    if not url.startswith("https://"):
        return Fetched(None, error="only https sources are read")
    request = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept": "text/html,text/plain,*/*;q=0.5"})  # noqa: S310 - https only, checked above
    try:
        with urllib.request.urlopen(request, timeout=timeout) as answer:  # noqa: S310 - https only, checked above
            body = answer.read(MAX_PAGE)
            kind = answer.headers.get_content_type()
            charset = answer.headers.get_content_charset() or "utf-8"
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return Fetched(None, error=str(exc))
    return Fetched(body.decode(charset, errors="replace"), html="html" in kind)


def cited(claims: dict[str, Any]) -> list[dict[str, Any]]:
    """Every external document a chapter quotes."""
    return [
        {
            "claim": cid,
            "url": str(e.get("url") or ""),
            "excerpt": str(e.get("excerpt") or ""),
            "offline": str(e.get("offline") or ""),
        }
        for cid, claim in claims.items()
        for e in claim.get("evidence") or []
        if isinstance(e, dict) and e.get("type") == "external-doc"
    ]


def check(quotes: list[dict[str, Any]], get: Callable[[str], Fetched] = fetch) -> list[dict[str, Any]]:
    """The outcome of each quote; every page is read once."""
    pages = sorted({q["url"].partition("#")[0] for q in quotes})
    with ThreadPoolExecutor(max_workers=4) as pool:
        found = dict(zip(pages, pool.map(get, pages), strict=True))
    out = []
    for q in quotes:
        page, _, anchor = q["url"].partition("#")
        got = found[page]
        if got.text is None:
            outcome = UNREACHABLE
        else:
            outcome = judge(got.text, got.html, anchor, q["excerpt"], q["offline"].startswith("builtin:"))
        row = {
            "claim": q["claim"],
            "url": q["url"],
            "excerpt_sha256": hashlib.sha256(q["excerpt"].encode("utf-8")).hexdigest(),
            "outcome": outcome,
        }
        if got.error:
            row["error"] = got.error
        out.append(row)
    return out


def write(chapter_dir: Path, rows: list[dict[str, Any]], today: str | None = None) -> None:
    """Record the outcomes. A page that did not answer keeps its earlier confirmation, with the date of that one."""
    path = chapter_dir / "qa" / FILE
    path.parent.mkdir(exist_ok=True)
    before = _read(path)
    earlier = {
        (r["url"], r["excerpt_sha256"]): {**r, "confirmed": r.get("confirmed", before["checked"])}
        for r in before["sources"]
        if r["outcome"] in GOOD
    }
    kept = [earlier.get((r["url"], r["excerpt_sha256"]), r) if r["outcome"] == UNREACHABLE else r for r in rows]
    data = {"checked": today or datetime.now(UTC).strftime("%Y-%m-%d"), "sources": kept}
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def _read(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {"checked": None, "sources": []}
    data: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return data


def recorded(chapter_dir: Path, claims: dict[str, Any]) -> dict[str, Any]:
    """The last live check, counted for the excerpts as they are now: a changed excerpt has not been compared.

    ``checked`` is the date of the oldest comparison that is still counted.
    """
    data = _read(chapter_dir / "qa" / FILE)
    quotes = cited(claims)
    last = {(r["url"], r["excerpt_sha256"]): r["outcome"] for r in data["sources"]}
    outcomes = [last.get((q["url"], hashlib.sha256(q["excerpt"].encode("utf-8")).hexdigest())) for q in quotes]
    return {
        "checked": min([data["checked"], *(r["confirmed"] for r in data["sources"] if "confirmed" in r)])
        if data["checked"]
        else None,
        "total": len(quotes),
        "found": sum(1 for o in outcomes if o in GOOD),
        "problems": sum(1 for o in outcomes if o is not None and o not in GOOD),
        "not_compared": sum(1 for o in outcomes if o is None),
    }
