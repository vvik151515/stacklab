"""Is the evidence behind the claims of a chapter still there (ADR 0006)?

Each kind of evidence has a function that returns what is wrong with it, or
``None`` when it was confirmed here. A claim passes when nothing is wrong and
at least one piece of evidence that does not depend on AI was confirmed.
"""

from __future__ import annotations

import hashlib
import platform
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from stacklab.core import coderef
from stacklab.qa.examples import ExampleRun

Evidence = Mapping[str, Any]
NOT_CONFIRMED = ""  # nothing to report here, but it does not count either


@dataclass(frozen=True)
class Around:
    """What the evidence of a chapter may refer to."""

    runs: Mapping[str, ExampleRun]
    chapter_dir: Path
    repo_root: Path
    repos: Mapping[str, Path]


def _run(ev: Evidence, around: Around) -> str | None:
    r = around.runs.get(str(ev.get("example")))
    if r is None:
        return f"run evidence names unknown example {ev.get('example')!r}"
    if not r.passed:
        return f"run evidence: example {r.id} did not pass"
    if ev.get("output_sha256") and ev["output_sha256"] != r.stdout_sha256:
        return f"run evidence: example {r.id} output hash changed"
    return None


def _code(ev: Evidence, around: Around) -> str | None:
    root = around.repos.get(str(ev["repo"])) if ev.get("repo") else around.repo_root
    if root is None:
        return f"code evidence: repo {ev.get('repo')!r} is not in the local config [repos]"
    try:
        snip = coderef.resolve(root, str(ev.get("path")), ev.get("symbol"), ev.get("lines"))
    except coderef.CodeRefError as exc:
        return f"code evidence: {exc}"
    if snip.sha256 != ev.get("sha256"):
        return f"code evidence: {snip.path} changed (sha256 {snip.sha256})"
    return None


def _external_data(ev: Evidence, around: Around) -> str | None:
    path = around.chapter_dir / str(ev.get("path", ""))
    if not ev.get("path") or not path.is_file():
        return f"external-data: file not found: {ev.get('path')}"
    if hashlib.sha256(path.read_bytes()).hexdigest() != ev.get("sha256"):
        return f"external-data: {ev.get('path')} does not match its sha256"
    return None


def _hand(ev: Evidence, _: Around) -> str | None:
    return None if ev.get("by") and ev.get("checked") else "hand evidence needs by= and checked="


def _external_doc(ev: Evidence, _: Around) -> str | None:
    excerpt, offline = str(ev.get("excerpt") or ""), str(ev.get("offline") or "")
    if offline and (problem := offline_excerpt_problem(offline, excerpt)):
        return f"external-doc: {problem}"
    if excerpt and hashlib.sha256(excerpt.encode("utf-8")).hexdigest() == ev.get("excerpt_sha256"):
        return None
    return NOT_CONFIRMED  # the standard check reports the details


KINDS: dict[str, Callable[[Evidence, Around], str | None]] = {
    "run": _run,
    "code": _code,
    "external-data": _external_data,
    "hand": _hand,
    "external-doc": _external_doc,
}


def check_evidence(
    claims: Mapping[str, Any],
    runs: Mapping[str, ExampleRun],
    chapter_dir: Path,
    repo_root: Path,
    repos: Mapping[str, Path] | None = None,
) -> dict[str, list[str]]:
    """Problems per claim id."""
    around = Around(runs, chapter_dir, repo_root, repos or {})
    out: dict[str, list[str]] = {}
    for cid, claim in claims.items():
        found = [
            KINDS[ev["type"]](ev, around)
            for ev in claim.get("evidence") or []
            if isinstance(ev, dict) and ev.get("type") in KINDS
        ]
        out[cid] = [p for p in found if p]
        if None not in found:
            out[cid].append("no AI-independent evidence confirmed by this run")
    return out


def offline_excerpt_problem(offline: str, excerpt: str) -> str | None:
    """Check an excerpt against documentation installed with Python itself.

    ``pydoc:<topic>`` names a topic of the Language Reference as shipped in
    ``pydoc_data`` (what ``help("<topic>")`` shows); ``builtin:<name>`` is the
    docstring of a built-in or of its method, e.g. ``builtin:str.find`` (what
    ``help(<name>)`` shows). The check needs no network and no judgement: the
    excerpt must occur in that text, whitespace aside.
    """
    kind, _, name = offline.partition(":")
    if kind == "pydoc":
        import pydoc_data.topics

        text = pydoc_data.topics.topics.get(name)
        if text is None:
            return f"pydoc has no topic {name!r}"
        where = f"pydoc topic {name!r}"
    elif kind == "builtin":
        import builtins

        obj: Any = builtins
        for part in name.split("."):  # str.find: a method of a built-in type
            obj = getattr(obj, part, None)
        text = getattr(obj, "__doc__", None) if obj is not None else None
        if not text:
            return f"no built-in {name!r} with a docstring"
        where = f"the docstring of {name}()"
    else:
        return f"unknown offline source {offline!r} (supported: pydoc:<topic>, builtin:<name>)"
    if " ".join(excerpt.split()) not in " ".join(text.split()):
        return f"the excerpt does not occur in {where} of Python {platform.python_version()}"
    return None
