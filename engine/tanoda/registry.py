"""Curriculum registry: planned chapters, completion dimensions and release gates.

Completion is computed, never hand-edited:

* A dimension whose feature arrives in a later milestone than the engine's
  current ``FEATURE_LEVEL`` is ``not_available``. It is not a failure.
* A chapter without a content directory is ``planned`` in every available
  dimension.
* Otherwise the state comes from the QA result file
  ``<chapter_dir>/qa/status.json``, which the verification pipeline (M11)
  writes. A recorded state is trusted only while the recorded
  ``content_hash`` matches the chapter's current content. If the content
  changed, the state becomes ``stale``.

A milestone gate requires ``done`` for every chapter targeted at or before
that milestone, in every dimension available at that milestone. The v1.0
gate therefore requires every chapter in every dimension.
"""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field
from enum import StrEnum
from pathlib import Path
from typing import Any

import yaml

from tanoda import FEATURE_LEVEL

MILESTONE_RE = re.compile(r"^v(\d+)\.(\d+)$")


class State(StrEnum):
    NOT_AVAILABLE = "not_available"
    PLANNED = "planned"
    IN_PROGRESS = "in_progress"
    FAILED = "failed"
    STALE = "stale"
    DONE = "done"


SYMBOL = {
    State.NOT_AVAILABLE: "·",
    State.PLANNED: "○",
    State.IN_PROGRESS: "◐",
    State.FAILED: "✗",
    State.STALE: "↻",
    State.DONE: "●",
}

RECORDABLE = {State.IN_PROGRESS, State.FAILED, State.DONE}


def milestone_key(m: str) -> tuple[int, int]:
    match = MILESTONE_RE.match(m)
    if not match:
        raise ValueError(f"invalid milestone {m!r} (expected vMAJOR.MINOR)")
    return int(match.group(1)), int(match.group(2))


@dataclass(frozen=True)
class Dimension:
    id: str
    hu: str
    en: str
    required_from: str


@dataclass(frozen=True)
class Chapter:
    id: str
    pack: str
    target: str
    hu: str
    en: str
    prerequisites: tuple[str, ...]
    competencies: tuple[str, ...]
    cases: tuple[str, ...] = ()  # case-study chapters that illustrate this one (ADR 0007)


@dataclass
class Registry:
    dimensions: list[Dimension]
    packs: dict[str, dict[str, Any]]
    chapters: list[Chapter]
    competencies: set[str]

    def chapter(self, cid: str) -> Chapter:
        for c in self.chapters:
            if c.id == cid:
                return c
        raise KeyError(cid)


@dataclass
class Problem:
    severity: str  # "error" | "warning"
    message: str


def load(content_root: Path) -> Registry:
    data = yaml.safe_load((content_root / "registry.yaml").read_text(encoding="utf-8"))
    comp = yaml.safe_load((content_root / "competencies.yaml").read_text(encoding="utf-8"))
    if data.get("schema") != 1:
        raise ValueError("unsupported registry schema")
    dims = [Dimension(d["id"], d["hu"], d["en"], d["required_from"]) for d in data["dimensions"]]
    chapters = [
        Chapter(
            id=c["id"],
            pack=c["pack"],
            target=c["target"],
            hu=c["hu"],
            en=c["en"],
            prerequisites=tuple(c.get("prerequisites", [])),
            competencies=tuple(c.get("competencies", [])),
            cases=tuple(c.get("cases", [])),
        )
        for c in data["chapters"]
    ]
    return Registry(dims, data["packs"], chapters, set(comp["competencies"]))


def validate(reg: Registry) -> list[Problem]:
    problems: list[Problem] = []

    def err(msg: str) -> None:
        problems.append(Problem("error", msg))

    dim_ids = [d.id for d in reg.dimensions]
    for dup in {x for x in dim_ids if dim_ids.count(x) > 1}:
        err(f"duplicate dimension id {dup}")
    for d in reg.dimensions:
        try:
            milestone_key(d.required_from)
        except ValueError as exc:
            err(f"dimension {d.id}: {exc}")

    ids = [c.id for c in reg.chapters]
    for dup in sorted({x for x in ids if ids.count(x) > 1}):
        err(f"duplicate chapter id {dup}")
    known = set(ids)
    for c in reg.chapters:
        if c.pack not in reg.packs:
            err(f"{c.id}: unknown pack {c.pack!r}")
        elif not c.id.startswith(c.pack):
            err(f"{c.id}: id does not start with its pack letter {c.pack!r}")
        try:
            milestone_key(c.target)
        except ValueError as exc:
            err(f"{c.id}: {exc}")
            continue
        if not c.hu.strip() or not c.en.strip():
            err(f"{c.id}: missing Hungarian or English title")
        if not c.competencies:
            err(f"{c.id}: no competency mapping")
        for comp in c.competencies:
            if comp not in reg.competencies:
                err(f"{c.id}: unknown competency {comp!r}")
        for p in c.prerequisites:
            if p not in known:
                err(f"{c.id}: unknown prerequisite {p}")
            elif p == c.id:
                err(f"{c.id}: depends on itself")
            else:
                pt = reg.chapter(p).target
                if MILESTONE_RE.match(pt) and milestone_key(pt) > milestone_key(c.target):
                    err(f"{c.id} (target {c.target}) depends on {p}, which is planned later ({pt})")

        for case in c.cases:
            if case not in known:
                err(f"{c.id}: unknown case chapter {case}")
            elif case == c.id:
                err(f"{c.id}: lists itself as a case")
            elif not reg.packs.get(reg.chapter(case).pack, {}).get("case_study"):
                err(f"{c.id}: case {case} is not in a case-study pack")

    cycle = _find_cycle(reg)
    if cycle:
        err("prerequisite cycle: " + " -> ".join(cycle))
    return problems


def _find_cycle(reg: Registry) -> list[str] | None:
    graph = {c.id: [p for p in c.prerequisites if p != c.id] for c in reg.chapters}
    color: dict[str, int] = {}
    stack: list[str] = []

    def visit(n: str) -> list[str] | None:
        color[n] = 1
        stack.append(n)
        for m in graph.get(n, []):
            if m not in graph:
                continue
            if color.get(m) == 1:
                return [*stack[stack.index(m) :], m]
            if color.get(m) is None:
                found = visit(m)
                if found:
                    return found
        stack.pop()
        color[n] = 2
        return None

    for node in graph:
        if color.get(node) is None:
            found = visit(node)
            if found:
                return found
    return None


# --- completion -----------------------------------------------------------------


def content_hash(chapter_dir: Path) -> str:
    """Hash of every file in the chapter directory except the QA output itself."""
    h = hashlib.sha256()
    for path in sorted(p for p in chapter_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(chapter_dir).as_posix()
        if rel.startswith("qa/"):
            continue
        h.update(rel.encode() + b"\0" + path.read_bytes() + b"\0")
    return h.hexdigest()


@dataclass
class ChapterStatus:
    chapter: Chapter
    states: dict[str, State] = field(default_factory=dict)
    located: bool = False


def compute(reg: Registry, pack_roots: dict[str, Path], level: str = FEATURE_LEVEL) -> list[ChapterStatus]:
    """``pack_roots`` maps a pack id to the directory holding its chapter folders."""
    out: list[ChapterStatus] = []
    for c in reg.chapters:
        st = ChapterStatus(c)
        root = pack_roots.get(c.pack)
        chapter_dir = root / c.id if root else None
        st.located = bool(chapter_dir and chapter_dir.is_dir())
        recorded: dict[str, Any] = {}
        current_hash = None
        if chapter_dir is not None and st.located:
            current_hash = content_hash(chapter_dir)
            status_file = chapter_dir / "qa" / "status.json"
            if status_file.is_file():
                recorded = json.loads(status_file.read_text(encoding="utf-8")).get("dimensions", {})
        for d in reg.dimensions:
            if milestone_key(d.required_from) > milestone_key(level):
                st.states[d.id] = State.NOT_AVAILABLE
            elif not st.located:
                st.states[d.id] = State.PLANNED
            else:
                st.states[d.id] = _recorded_state(recorded.get(d.id), current_hash)
        out.append(st)
    return out


def _recorded_state(entry: Any, current_hash: str | None) -> State:
    if not isinstance(entry, dict):
        return State.IN_PROGRESS
    try:
        state = State(str(entry.get("state")))
    except ValueError:
        return State.IN_PROGRESS
    if state not in RECORDABLE:
        return State.IN_PROGRESS
    if entry.get("content_hash") != current_hash:
        return State.STALE
    return state


@dataclass
class GateResult:
    milestone: str
    ok: bool
    missing: list[str]


def gate(reg: Registry, statuses: list[ChapterStatus], milestone: str) -> GateResult:
    mk = milestone_key(milestone)
    required_dims = [d for d in reg.dimensions if milestone_key(d.required_from) <= mk]
    missing: list[str] = []
    for st in statuses:
        if milestone_key(st.chapter.target) > mk:
            continue
        for d in required_dims:
            if milestone_key(d.required_from) > milestone_key(FEATURE_LEVEL):
                missing.append(f"{st.chapter.id}/{d.id}: feature not implemented yet (needs {d.required_from})")
            elif st.states.get(d.id) is not State.DONE:
                missing.append(f"{st.chapter.id}/{d.id}: {st.states.get(d.id)}")
    return GateResult(milestone, not missing, missing)


def render_markdown(reg: Registry, statuses: list[ChapterStatus], level: str = FEATURE_LEVEL) -> str:
    lines = [
        "# Tananyag-nyilvántartás / Curriculum status",
        "",
        "> Generated by `tanoda registry report`. Do not edit.",
        "",
        f"Engine feature level: **{level}**. Chapters: **{len(statuses)}**.",
        "",
        "Legend: " + " · ".join(f"{SYMBOL[s]} {s.value}" for s in State),
        "",
    ]
    total = {s: 0 for s in State}
    for st in statuses:
        for s in st.states.values():
            total[s] += 1
    lines.append("Totals (chapter × dimension): " + ", ".join(f"{s.value} {n}" for s, n in total.items() if n))
    lines.append("")
    header = "| Chapter | Title | Pack | Target | " + " | ".join(d.id for d in reg.dimensions) + " |"
    lines += [header, "|" + "---|" * (4 + len(reg.dimensions))]
    for st in statuses:
        c = st.chapter
        cells = " | ".join(SYMBOL[st.states[d.id]] for d in reg.dimensions)
        lines.append(f"| {c.id} | {c.hu} / {c.en} | {c.pack} | {c.target} | {cells} |")
    lines.append("")
    lines.append("Dimensions: " + "; ".join(f"`{d.id}` = {d.hu} (from {d.required_from})" for d in reg.dimensions))
    lines.append("")
    with_cases = [st.chapter for st in statuses if st.chapter.cases]
    if with_cases:
        lines += ["## Case-study examples", "", "| Chapter | Examples |", "|---|---|"]
        lines += [f"| {c.id} {c.hu} | {', '.join(c.cases)} |" for c in with_cases]
        lines.append("")
    return "\n".join(lines)
