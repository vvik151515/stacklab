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

A private pack brings its own ``registry.yaml`` (ADR 0028). Its chapters are
inserts: they have a place in the learning path but no number, so the public
path has no gaps without them, and no public chapter may depend on one.
"""

from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Callable
from dataclasses import dataclass, field, replace
from enum import StrEnum
from pathlib import Path
from typing import Any

import yaml

from stacklab import FEATURE_LEVEL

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
    blocking: bool = True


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
    origin: str | None = None  # the chapter of the first plan this one was split from (ADR 0028)
    insert: bool = False  # from a private pack: placed in the path, not numbered
    twins: tuple[str, ...] = ()  # an insert's public chapters that teach the same knowledge


@dataclass(frozen=True)
class Stage:
    id: str
    hu: str
    en: str
    chapters: tuple[str, ...]
    goal: str = ""
    outcomes: dict[str, str] = field(default_factory=dict)  # what the learner can do alone at the end
    project: str | None = None  # the chapter that closes the stage and proves the outcomes


OUTCOMES = ("plan", "build", "check", "operate")


@dataclass(frozen=True)
class Station:
    """A stop on the shorter route: its chapters are its goals and what they depend on (ADR 0028)."""

    id: str
    hu: str
    en: str
    goal: str
    goals: tuple[str, ...]


THREAD_FORMS = ("python", "files")


@dataclass(frozen=True)
class Thread:
    """A program that grows across chapters (ADR 0012)."""

    id: str
    hu: str
    en: str
    chapters: tuple[str, ...]
    form: str = "python"  # python: one program; files: scripts, pages, configuration (ADR 0020)


@dataclass
class Registry:
    dimensions: list[Dimension]
    packs: dict[str, dict[str, Any]]
    chapters: list[Chapter]
    competencies: set[str]
    stages: list[Stage] = field(default_factory=list)
    threads: list[Thread] = field(default_factory=list)
    route: list[Station] = field(default_factory=list)
    introduces: dict[str, tuple[str, ...]] = field(default_factory=dict)  # the syllabus of the private packs

    def chapter(self, cid: str) -> Chapter:
        for c in self.chapters:
            if c.id == cid:
                return c
        raise KeyError(cid)

    @property
    def path(self) -> list[str]:
        """Chapter ids in learning order; registry order when no stages are defined."""
        if not self.stages:
            return [c.id for c in self.chapters]
        return [cid for s in self.stages for cid in s.chapters]

    def number(self, cid: str) -> int | None:
        """The chapter's number: its 1-based position in the learning path. An insert has none."""
        inserts = {c.id for c in self.chapters if c.insert}
        numbered = [c for c in self.path if c not in inserts]
        return numbered.index(cid) + 1 if cid in numbered else None

    def stations(self) -> dict[str, str]:
        """Chapter -> the first station of the shorter route that needs it."""
        out: dict[str, str] = {}
        for s in self.route:
            for goal in s.goals:
                for cid in (goal, *self.ancestors(goal)):
                    out.setdefault(cid, s.id)
        return out

    def stage_of(self, cid: str) -> Stage | None:
        return next((s for s in self.stages if cid in s.chapters), None)

    def ancestors(self, cid: str) -> set[str]:
        """Every chapter this one depends on, directly or through others."""
        known = {c.id: c for c in self.chapters}
        seen: set[str] = set()
        todo = list(known[cid].prerequisites) if cid in known else []
        while todo:
            p = todo.pop()
            if p not in seen and p in known:
                seen.add(p)
                todo.extend(known[p].prerequisites)
        return seen

    def thread_of(self, cid: str) -> tuple[Thread, str | None] | None:
        """The thread the chapter belongs to and the thread chapter before it."""
        for t in self.threads:
            if cid in t.chapters:
                i = t.chapters.index(cid)
                return t, (t.chapters[i - 1] if i else None)
        return None

    def closes_stage(self, cid: str) -> Stage | None:
        """The stage this chapter closes: its project, or its last chapter in a Python program thread."""
        stage = self.stage_of(cid)
        if stage is None:
            return None
        if stage.project:
            return stage if stage.project == cid else None
        programs = [c for c in stage.chapters if (t := self.thread_of(c)) and t[0].form == "python"]
        return stage if programs and programs[-1] == cid else None


@dataclass
class Problem:
    severity: str  # "error" | "warning"
    message: str


def _chapter(c: dict[str, Any], pack: str, insert: bool = False) -> Chapter:
    return Chapter(
        id=c["id"],
        pack=pack,
        target=c["target"],
        hu=c["hu"],
        en=c["en"],
        prerequisites=tuple(c.get("prerequisites", [])),
        competencies=tuple(c.get("competencies", [])),
        cases=tuple(c.get("cases", [])),
        origin=c.get("origin"),
        insert=insert,
        twins=tuple(c.get("twins", [])),
    )


def _add_pack(reg: Registry, file: Path) -> None:
    """Add a private pack's chapters, each at its place after another chapter."""
    data = yaml.safe_load(file.read_text(encoding="utf-8"))
    if data.get("schema") != 1:
        raise ValueError(f"{file}: unsupported pack registry schema")
    pack = dict(data["pack"])
    pid = str(pack.pop("id"))
    if pid in reg.packs:
        raise ValueError(f"{file}: pack {pid} is already in the registry")
    reg.packs[pid] = pack
    for c in data["chapters"]:
        reg.chapters.append(_chapter(c, pid, insert=True))
        place = next((i for i, s in enumerate(reg.stages) if c["after"] in s.chapters), None)
        if place is None:
            raise ValueError(f"{file}: {c['id']} comes after {c['after']}, which is not in the learning path")
        chapters = list(reg.stages[place].chapters)
        chapters.insert(chapters.index(c["after"]) + 1, c["id"])
        reg.stages[place] = replace(reg.stages[place], chapters=tuple(chapters))
    for sid, goals in (data.get("route") or {}).items():
        at = next((i for i, s in enumerate(reg.route) if s.id == sid), None)
        if at is None:
            raise ValueError(f"{file}: unknown station {sid}")
        reg.route[at] = replace(reg.route[at], goals=(*reg.route[at].goals, *goals))
    reg.introduces.update({k: tuple(v or ()) for k, v in (data.get("introduces") or {}).items()})


def load(content_root: Path, pack_roots: dict[str, Path] | None = None) -> Registry:
    """The public registry; with ``pack_roots``, also the chapters of the private packs that are installed."""
    data = yaml.safe_load((content_root / "registry.yaml").read_text(encoding="utf-8"))
    comp = yaml.safe_load((content_root / "competencies.yaml").read_text(encoding="utf-8"))
    if data.get("schema") != 1:
        raise ValueError("unsupported registry schema")
    dims = [
        Dimension(d["id"], d["hu"], d["en"], d["required_from"], bool(d.get("blocking", True)))
        for d in data["dimensions"]
    ]
    chapters = [_chapter(c, c["pack"]) for c in data["chapters"]]
    stages = [
        Stage(
            s["id"],
            s["hu"],
            s["en"],
            tuple(s.get("chapters", [])),
            s.get("goal", ""),
            dict(s.get("outcomes") or {}),
            s.get("project"),
        )
        for s in data.get("stages", [])
    ]
    threads = [
        Thread(t["id"], t["hu"], t["en"], tuple(t.get("chapters", [])), t.get("form", "python"))
        for t in data.get("threads", [])
    ]
    route = [Station(s["id"], s["hu"], s["en"], s["goal"], tuple(s["goals"])) for s in data.get("route", [])]
    reg = Registry(dims, data["packs"], chapters, set(comp["competencies"]), stages, threads, route)
    for root in (pack_roots or {}).values():
        if (root / "registry.yaml").is_file():
            _add_pack(reg, root / "registry.yaml")
    return reg


def validate(reg: Registry) -> list[Problem]:
    problems: list[Problem] = []

    def err(msg: str) -> None:
        problems.append(Problem("error", msg))

    for dup in _repeated([d.id for d in reg.dimensions]):
        err(f"duplicate dimension id {dup}")
    for d in reg.dimensions:
        try:
            milestone_key(d.required_from)
        except ValueError as exc:
            err(f"dimension {d.id}: {exc}")
    for dup in _repeated([c.id for c in reg.chapters]):
        err(f"duplicate chapter id {dup}")
    for c in reg.chapters:
        _validate_chapter(c, reg, err)
    _validate_inserts(reg, err)
    if cycle := _find_cycle(reg):
        err("prerequisite cycle: " + " -> ".join(cycle))
    if reg.stages:
        _validate_stages(reg, err)
    _validate_route_and_threads(reg, err)
    return problems


def _repeated(ids: list[str]) -> list[str]:
    return sorted({x for x in ids if ids.count(x) > 1})


def _validate_chapter(c: Chapter, reg: Registry, err: Callable[[str], None]) -> None:
    if c.pack not in reg.packs:
        err(f"{c.id}: unknown pack {c.pack!r}")
    elif not c.id.startswith(c.pack):
        err(f"{c.id}: id does not start with its pack letter {c.pack!r}")
    try:
        milestone_key(c.target)
    except ValueError as exc:
        err(f"{c.id}: {exc}")
        return
    if not c.hu.strip() or not c.en.strip():
        err(f"{c.id}: missing Hungarian or English title")
    if not c.competencies:
        err(f"{c.id}: no competency mapping")
    for comp in c.competencies:
        if comp not in reg.competencies:
            err(f"{c.id}: unknown competency {comp!r}")
    _validate_links(c, reg, err)


def _validate_links(c: Chapter, reg: Registry, err: Callable[[str], None]) -> None:
    """The chapters it builds on, and its cases."""
    known = {x.id: x for x in reg.chapters}
    for p in c.prerequisites:
        if p not in known:
            err(f"{c.id}: unknown prerequisite {p}")
        elif p == c.id:
            err(f"{c.id}: depends on itself")
        else:
            pt = known[p].target
            if MILESTONE_RE.match(pt) and milestone_key(pt) > milestone_key(c.target):
                err(f"{c.id} (target {c.target}) depends on {p}, which is planned later ({pt})")
    for case in c.cases:
        if case not in known:
            err(f"{c.id}: unknown case chapter {case}")
        elif case == c.id:
            err(f"{c.id}: lists itself as a case")
        elif not reg.packs.get(known[case].pack, {}).get("case_study"):
            err(f"{c.id}: case {case} is not in a case-study pack")


def _validate_inserts(reg: Registry, err: Callable[[str], None]) -> None:
    """The public course is complete without the private packs (ADR 0028)."""
    inserts = {c.id for c in reg.chapters if c.insert}
    public = {c.id for c in reg.chapters} - inserts
    for c in reg.chapters:
        if c.id in public:
            for other in {*c.prerequisites, *c.cases} & inserts:
                err(f"{c.id}: a public chapter must not need {other}, which is in a private pack")
            continue
        if not c.twins:
            err(f"{c.id}: a private chapter needs twins, the public chapters that teach the same knowledge")
        for t in c.twins:
            if t not in public:
                err(f"{c.id}: twin {t} is not a public chapter")


def _validate_stages(reg: Registry, err: Callable[[str], None]) -> None:
    """The learning path: every chapter once, after the ones it needs."""
    for dup in _repeated([s.id for s in reg.stages]):
        err(f"duplicate stage id {dup}")
    known, path = {c.id for c in reg.chapters}, reg.path
    for cid in _repeated(path):
        err(f"{cid} appears more than once in the learning path")
    for cid in path:
        if cid not in known:
            err(f"learning path: unknown chapter {cid}")
    for c in reg.chapters:
        if c.id not in path:
            err(f"{c.id}: not in the learning path (stages)")
            continue
        for p in c.prerequisites:
            if p in path and path.index(p) > path.index(c.id):
                err(f"{c.id} (number {reg.number(c.id)}) depends on {p}, which comes later in the path")
    for s in reg.stages:
        if s.project and s.project not in s.chapters:
            err(f"stage {s.id}: its project {s.project} is not one of its chapters")
        if s.outcomes and set(s.outcomes) != set(OUTCOMES):
            err(f"stage {s.id}: outcomes must say {', '.join(OUTCOMES)}")


def _validate_route_and_threads(reg: Registry, err: Callable[[str], None]) -> None:
    known, path = {c.id for c in reg.chapters}, reg.path
    for st in reg.route:
        for goal in st.goals:
            if goal not in known:
                err(f"station {st.id}: unknown chapter {goal}")
    for t in reg.threads:
        for cid in t.chapters:
            if cid not in known:
                err(f"thread {t.id}: unknown chapter {cid}")
        order = [path.index(c) for c in t.chapters if c in path]
        if order != sorted(order):
            err(f"thread {t.id}: chapters are not in learning-path order")
        if t.form not in THREAD_FORMS:
            err(f"thread {t.id}: form must be one of {', '.join(THREAD_FORMS)}")
    for cid in _repeated([c for t in reg.threads for c in t.chapters]):
        err(f"{cid}: belongs to more than one thread")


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


BINARY_SUFFIXES = frozenset({".png", ".jpg", ".jpeg", ".gif", ".webp", ".docx", ".pdf"})
# Records about the content, not content: recording a review must not make it stale.
NOT_CONTENT = frozenset({"review.yaml", "REVIEW.md"})


def content_hash(chapter_dir: Path) -> str:
    """Hash of every file in the chapter directory except the QA output and the review records.

    Text files are hashed with LF line endings: git stores LF (.gitattributes),
    and a Windows working copy with CRLF holds the same content.
    """
    h = hashlib.sha256()
    for path in sorted(p for p in chapter_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(chapter_dir).as_posix()
        if rel.startswith("qa/") or rel in NOT_CONTENT:
            continue
        data = path.read_bytes()
        if path.suffix.lower() not in BINARY_SUFFIXES:
            data = data.replace(b"\r\n", b"\n")
        h.update(rel.encode() + b"\0" + data + b"\0")
    return h.hexdigest()


@dataclass
class ChapterStatus:
    chapter: Chapter
    states: dict[str, State] = field(default_factory=dict)
    located: bool = False


def compute(reg: Registry, pack_roots: dict[str, Path], level: str = FEATURE_LEVEL) -> list[ChapterStatus]:
    """``pack_roots`` maps a pack id to the directory holding its chapter folders."""
    from stacklab.qa import review

    out: list[ChapterStatus] = []
    for c in reg.chapters:
        st = ChapterStatus(c)
        root = pack_roots.get(c.pack)
        chapter_dir = root / c.id if root else None
        st.located = bool(chapter_dir and chapter_dir.is_dir())
        recorded: dict[str, Any] = {}
        reviews: list[review.Review] = []
        current_hash = None
        if chapter_dir is not None and st.located:
            current_hash = content_hash(chapter_dir)
            reviews = review.load(chapter_dir)
            status_file = chapter_dir / "qa" / "status.json"
            if status_file.is_file():
                recorded = json.loads(status_file.read_text(encoding="utf-8")).get("dimensions", {})
        for d in reg.dimensions:
            if milestone_key(d.required_from) > milestone_key(level):
                st.states[d.id] = State.NOT_AVAILABLE
            elif not st.located:
                st.states[d.id] = State.PLANNED
            elif d.id in review.BY_DIMENSION:
                st.states[d.id] = review.state(reviews, review.BY_DIMENSION[d.id], current_hash or "")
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
    open: list[str] = field(default_factory=list)  # non-blocking dimensions not done: visible, not failing


def gate(reg: Registry, statuses: list[ChapterStatus], milestone: str) -> GateResult:
    mk = milestone_key(milestone)
    required_dims = [d for d in reg.dimensions if milestone_key(d.required_from) <= mk]
    missing: list[str] = []
    open_items: list[str] = []
    for st in statuses:
        if milestone_key(st.chapter.target) > mk:
            continue
        for d in required_dims:
            if not d.blocking:
                if st.states.get(d.id) is not State.DONE:
                    open_items.append(f"{st.chapter.id}/{d.id}: {st.states.get(d.id)}")
                continue
            if st.states.get(d.id) is State.NOT_AVAILABLE:  # judged at the level the statuses were computed at
                missing.append(f"{st.chapter.id}/{d.id}: feature not implemented yet (needs {d.required_from})")
            elif st.states.get(d.id) is not State.DONE:
                missing.append(f"{st.chapter.id}/{d.id}: {st.states.get(d.id)}")
    return GateResult(milestone, not missing, missing, open_items)


def render_markdown(reg: Registry, statuses: list[ChapterStatus], level: str = FEATURE_LEVEL) -> str:
    lines = [
        "# Tananyag-nyilvántartás / Curriculum status",
        "",
        "> Generated by `stacklab registry report`. Do not edit.",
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
    lines += [
        "Chapters are listed in the recommended learning order; the number is the position in it.",
        "",
    ]
    header = "| # | Chapter | Title | Pack | Target | " + " | ".join(d.id for d in reg.dimensions) + " |"
    lines += [header, "|" + "---|" * (5 + len(reg.dimensions))]
    path = reg.path
    for st in sorted(statuses, key=lambda st: path.index(st.chapter.id) if st.chapter.id in path else len(path)):
        c = st.chapter
        cells = " | ".join(SYMBOL[st.states[d.id]] for d in reg.dimensions)
        num = reg.number(c.id) or "–"
        lines.append(f"| {num} | {c.id} | {c.hu} / {c.en} | {c.pack} | {c.target} | {cells} |")
    lines.append("")
    lines.append(
        "Dimensions: "
        + "; ".join(
            f"`{d.id}` = {d.hu} (from {d.required_from}{'' if d.blocking else ', visible but not blocking'})"
            for d in reg.dimensions
        )
    )
    lines.append("")
    lines.append(
        "The learner's own feedback (clarity, usability, difficulty) is given in the app and stays in the "
        "learner database; it is not a dimension and never counts as approval (ADR 0014)."
    )
    lines.append("")
    if reg.stages:
        lines += ["## Learning path", "", "| Stage | Chapters |", "|---|---|"]
        lines += [
            f"| {i}. {s.hu} / {s.en} | " + ", ".join(f"{reg.number(c)} {c}" for c in s.chapters) + " |"
            for i, s in enumerate(reg.stages, 1)
        ]
        lines.append("")
    if reg.route:
        station = reg.stations()
        lines += ["## Shorter route", "", "| Station | New chapters | Together |", "|---|---|---|"]
        together = 0
        for r in reg.route:
            new = [c for c in path if station.get(c) == r.id]
            together += len(new)
            lines.append(f"| {r.hu} / {r.en} | {', '.join(new)} | {together} |")
        lines.append("")
    if reg.threads:
        lines += ["## Programs that grow across chapters", "", "| Program | Chapters |", "|---|---|"]
        lines += [f"| {t.hu} / {t.en} | {' → '.join(t.chapters)} |" for t in reg.threads]
        lines.append("")
    with_cases = [st.chapter for st in statuses if st.chapter.cases]
    if with_cases:
        lines += ["## Case-study examples", "", "| Chapter | Examples |", "|---|---|"]
        lines += [f"| {c.id} {c.hu} | {', '.join(c.cases)} |" for c in with_cases]
        lines.append("")
    return "\n".join(lines)
