"""Parse a chapter (Markdown with directives) into a JSON-serialisable AST.

The format is specified in docs/authoring/content-format.md. Parsing never fails on
content problems: it records what it sees (unknown directives, raw HTML,
unclosed blocks) and leaves the judgement to ``stacklab.core.validate``.
"""

from __future__ import annotations

import shlex
from dataclasses import dataclass, field
from typing import Any

import yaml
from markdown_it import MarkdownIt
from markdown_it.rules_inline import StateInline
from markdown_it.token import Token
from mdit_py_plugins.container import container_plugin
from mdit_py_plugins.front_matter import front_matter_plugin

DIRECTIVES = frozenset(
    {
        # content format (docs/authoring/content-format.md)
        "exercise", "prediction", "claim", "viz", "walkthrough", "scenario", "code-ref", "case",
        # chapter standard 1 (docs/authoring/chapter-standard.md)
        "prereq", "figure", "explain", "hint", "solution", "practice", "alternatives",
        "misconception", "check", "exam", "project", "summary",
        # chapter standard 2 (ADR 0012)
        "concept", "worked",
        # practice (ADR 0033)
        "trace",
        # two working programs side by side (ADR 0037)
        "compare",
    }
)  # fmt: skip
ATTACHED = frozenset({"explain", "hint", "solution"})  # shown at the element that for= names
NEEDS_FOR = ATTACHED | {"trace"}
NO_ID = frozenset({"code-ref", "prereq", "summary"}) | ATTACHED


@dataclass
class Node:
    type: str
    attrs: dict[str, Any] = field(default_factory=dict)
    children: list[Node] = field(default_factory=list)
    text: str | None = None
    line: int | None = None  # 1-based source line, where known

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {"type": self.type}
        if self.attrs:
            out["attrs"] = self.attrs
        if self.text is not None:
            out["text"] = self.text
        if self.children:
            out["children"] = [c.to_dict() for c in self.children]
        if self.line is not None:
            out["line"] = self.line
        return out

    def walk(self) -> list[Node]:
        nodes = [self]
        for c in self.children:
            nodes.extend(c.walk())
        return nodes


@dataclass
class ParsedChapter:
    meta: dict[str, Any]
    body: Node
    meta_error: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {"meta": self.meta, "body": self.body.to_dict()}


def _term_rule(state: StateInline, silent: bool) -> bool:
    """``[[term]]`` or ``[[term|label]]``: a glossary link."""
    src, pos = state.src, state.pos
    if not src.startswith("[[", pos):
        return False
    end = src.find("]]", pos + 2)
    if end < 0:
        return False
    inner = src[pos + 2 : end]
    if not inner.strip() or "\n" in inner or "[" in inner:
        return False
    if not silent:
        term, _, label = inner.partition("|")
        token = state.push("term", "", 0)
        token.meta = {"term": term.strip(), "label": (label or term).strip()}
    state.pos = end + 2
    return True


def _markdown() -> MarkdownIt:
    md = MarkdownIt("commonmark").enable("table")
    front_matter_plugin(md)
    # One catch-all container: unknown names are reported by the validator, not lost.
    container_plugin(md, "directive", validate=lambda params, *_: bool(params.strip()))
    md.inline.ruler.before("link", "term", _term_rule)
    return md


_MD = _markdown()


def parse_attrs(info: str) -> tuple[str, dict[str, str], str | None]:
    """``name key=value key="quoted value"`` -> (name, attrs, error)."""
    try:
        parts = shlex.split(info)
    except ValueError as exc:
        return info.split(" ", 1)[0], {}, f"cannot parse attributes: {exc}"
    if not parts:
        return "", {}, "empty directive"
    attrs: dict[str, str] = {}
    for p in parts[1:]:
        key, sep, value = p.partition("=")
        if not sep or not key:
            return parts[0], attrs, f"attribute {p!r} is not key=value"
        attrs[key] = value
    return parts[0], attrs, None


def parse_chapter(text: str) -> ParsedChapter:
    text = text.replace("\r\n", "\n")
    lines = text.split("\n")
    tokens = _MD.parse(text)
    meta: dict[str, Any] = {}
    meta_error: str | None = None
    root = Node("document")
    stack = [root]
    for tok in tokens:
        line = tok.map[0] + 1 if tok.map else None
        if tok.type == "front_matter":
            try:
                loaded = yaml.safe_load(tok.content) or {}
                if isinstance(loaded, dict):
                    meta = loaded
                else:
                    meta_error = "front matter is not a mapping"
            except yaml.YAMLError as exc:
                meta_error = f"front matter is not valid YAML: {exc}"
            continue
        if tok.type.endswith("_open"):
            node = _open_node(tok, lines)
            node.line = line
            stack[-1].children.append(node)
            stack.append(node)
        elif tok.type.endswith("_close"):
            stack.pop()
        elif tok.type == "inline":
            stack[-1].children.extend(_inline(tok.children or []))
        else:
            node = _leaf_node(tok)
            node.line = line
            stack[-1].children.append(node)
    return ParsedChapter(meta, root, meta_error)


def _open_node(tok: Token, lines: list[str]) -> Node:
    t = tok.type[: -len("_open")]
    if t == "heading":
        return Node("heading", {"level": int(tok.tag[1])})
    if t == "ordered_list":
        start = tok.attrGet("start")
        return Node("ordered_list", {"start": int(start)} if start else {})
    if t in ("th", "td"):
        style = tok.attrGet("style")
        align = str(style).removeprefix("text-align:") if style else None
        return Node("table_cell", {"header": t == "th", **({"align": align} if align else {})})
    if t == "container_directive":
        name, attrs, error = parse_attrs(tok.info.strip())
        node_attrs: dict[str, Any] = {"name": name, "params": attrs}
        if error:
            node_attrs["error"] = error
        # map[1] is the line of the closing marker; an unclosed block runs to the end of the file.
        end = tok.map[1] if tok.map else len(lines)
        if end >= len(lines) or not lines[end].strip().startswith(":::"):
            node_attrs["unclosed"] = True
        return Node("directive", node_attrs)
    mapping = {"tr": "table_row", "thead": "table_head", "tbody": "table_body"}
    return Node(mapping.get(t, t))


def _leaf_node(tok: Token) -> Node:
    if tok.type in ("fence", "code_block"):
        info = tok.info.strip()
        lang, attrs, error = parse_attrs(info) if info else ("", {}, None)
        node_attrs: dict[str, Any] = {"lang": lang, "params": attrs}
        if error:
            node_attrs["error"] = error
        return Node("code", node_attrs, text=tok.content)
    if tok.type == "hr":
        return Node("thematic_break")
    if tok.type == "html_block":
        return Node("raw_html", text=tok.content)
    return Node(tok.type, text=tok.content or None)


def _inline(tokens: list[Token]) -> list[Node]:
    root = Node("inline")
    stack = [root]
    for tok in tokens:
        if tok.type.endswith("_open"):
            t = tok.type[: -len("_open")]
            attrs: dict[str, Any] = {}
            if t == "link":
                attrs["href"] = str(tok.attrGet("href") or "")
            node = Node({"em": "emphasis"}.get(t, t), attrs)
            stack[-1].children.append(node)
            stack.append(node)
        elif tok.type.endswith("_close"):
            stack.pop()
        elif tok.type == "text":
            stack[-1].children.append(Node("text", text=tok.content))
        elif tok.type == "code_inline":
            stack[-1].children.append(Node("inline_code", text=tok.content))
        elif tok.type in ("softbreak", "hardbreak"):
            stack[-1].children.append(Node(tok.type))
        elif tok.type == "term":
            stack[-1].children.append(Node("term", {"term": tok.meta["term"]}, text=tok.meta["label"]))
        elif tok.type == "image":
            src = str(tok.attrGet("src") or "")
            stack[-1].children.append(Node("image", {"src": src}, text=tok.content))
        elif tok.type == "html_inline":
            stack[-1].children.append(Node("raw_html", text=tok.content))
        else:
            stack[-1].children.append(Node(tok.type, text=tok.content or None))
    return root.children
