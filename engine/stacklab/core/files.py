"""The files a chapter puts next to a program (ADR 0035).

``file name=belepes.log for="ex1 gy-hibas"`` is what the program finds in its
folder. ``file name=jelentes.txt after=ex5`` is what it must have written by
the end; ``stacklab qa run`` compares it.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from pathlib import Path, PurePosixPath

from stacklab.core.parse import Node
from stacklab.lab import sandbox

TASKS = ("exercise", "exam", "project")
NEWLINES = {"lf": "\n", "crlf": "\r\n"}


def encode(text: str, encoding: str = "utf-8", newline: str = "lf") -> bytes:
    """The exact bytes of a file. ``ValueError`` if the encoding is unknown or has no code for a letter."""
    if newline not in NEWLINES:
        raise ValueError(f"newline={newline}: only {' and '.join(NEWLINES)} exist")
    try:
        return text.replace("\r\n", "\n").replace("\n", NEWLINES[newline]).encode(encoding)
    except LookupError:
        raise ValueError(f"unknown encoding {encoding}") from None


def safe(name: str) -> bool:
    """A path inside the folder of the program, with forward slashes, that cannot replace the program itself."""
    path = PurePosixPath(name)
    clean = name == path.as_posix() and not path.is_absolute() and ".." not in path.parts and "\\" not in name
    return clean and ":" not in name and path.suffix not in ("", ".py")


def blocks(nodes: Iterable[Node]) -> list[Node]:
    return [n for n in nodes if n.type == "code" and n.attrs["lang"] == "file"]


def content(n: Node) -> bytes:
    p = n.attrs["params"]
    text = (n.text or "").rstrip("\n")
    return encode(text + "\n" if text else "", p.get("encoding", "utf-8"), p.get("newline", "lf"))


def given(nodes: Iterable[Node], target: str | None) -> dict[str, bytes]:
    """The files that lie next to one example or task when it starts."""
    return {
        n.attrs["params"]["name"]: content(n)
        for n in blocks(nodes)
        if target and target in n.attrs["params"].get("for", "").split()
    }


def shown(nodes: Iterable[Node], target: str) -> list[dict[str, str]]:
    """The same files as texts, with how each is stored: what a page shows, and what a test case starts from."""
    return [
        {
            "name": p["name"],
            "text": (n.text or "").rstrip("\n") + "\n" if (n.text or "").strip("\n") else "",
            "encoding": p.get("encoding", "utf-8"),
            "newline": p.get("newline", "lf"),
        }
        for n in blocks(nodes)
        if target in (p := n.attrs["params"]).get("for", "").split()
    ]


def expected(nodes: Iterable[Node], target: str | None) -> dict[str, bytes]:
    """The files an example must have written."""
    return {
        n.attrs["params"]["name"]: content(n)
        for n in blocks(nodes)
        if target and n.attrs["params"].get("after") == target
    }


def beside(nodes: Iterable[Node], chapter_dir: Path, params: Mapping[str, str]) -> dict[str, str | bytes]:
    """Everything in the folder of an example or a task: its ``file`` blocks and the files of ``data=``."""
    return {**sandbox.chapter_data(chapter_dir, params.get("data")), **given(nodes, params.get("id"))}


def problems(nodes: list[Node], targets: set[str], examples: set[str]) -> list[tuple[int | None, str]]:
    out: list[tuple[int | None, str]] = []
    seen: set[tuple[str, str, str]] = set()
    for n in blocks(nodes):
        p = n.attrs["params"]
        name = p.get("name", "")
        if not safe(name):
            out.append((n.line, f"file name={name or '?'}: a relative path with an ending is needed, not a .py file"))
            continue
        role = "for" if "for" in p else "after"
        if ("for" in p) == ("after" in p):
            out.append((n.line, f"file {name}: needs either for=<ids> or after=<example id>"))
            continue
        for target in p[role].split():
            if target not in (targets if role == "for" else examples):
                out.append((n.line, f"file {name}: nothing has the id {target}"))
            if (role, name, target) in seen:
                out.append((n.line, f"file {name}: given twice for {target}"))
            seen.add((role, name, target))
        try:
            content(n)
        except ValueError as exc:
            out.append((n.line, f"file {name}: {exc}"))
    return out
