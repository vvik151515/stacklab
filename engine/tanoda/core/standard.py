"""Chapter standard 1 (docs/chapter-standard.md): structural completeness checks.

``check`` returns, per registry dimension, the reasons the chapter does not
meet the standard yet. An empty list means the structural part is met. The
QA pipeline (M11) combines this with runs, source checks and reviews before
it marks a dimension done.
"""

from __future__ import annotations

import hashlib
import re
from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from tanoda import registry
from tanoda.core.parse import Node, ParsedChapter

INDEPENDENT_EVIDENCE = frozenset({"external-doc", "external-data", "hand", "run", "code"})
EXERCISE_KINDS = frozenset({"program", "debug", "predict", "parsons", "design"})
PRACTICE_KINDS = frozenset({"sysadmin", "enterprise"})
EXPLAIN_ITEM_RE = re.compile(r"^L(\d+)(?:-(\d+))?:")
ASK_AI_RE = re.compile(
    r"\b(kérdezd meg|kérd meg|ask)\b.{0,40}\b(AI|MI-t|Claude|ChatGPT|asszisztens\w*|assistant|chatbot)\b", re.I
)
DIMENSIONS = (
    "theory",
    "prerequisites",
    "glossary",
    "figures",
    "code_examples",
    "line_explanations",
    "exercises",
    "practice_examples",
    "case_analysis",
    "alternatives",
    "misconceptions",
    "quiz_exam",
    "solutions",
    "projects",
    "self_study",
    "source_verification",
)
MIN_CHECKS = 5


@dataclass
class StandardReport:
    missing: dict[str, list[str]] = field(default_factory=lambda: {d: [] for d in DIMENSIONS})
    exempt: dict[str, str] = field(default_factory=dict)

    def need(self, dimension: str, reason: str) -> None:
        self.missing[dimension].append(reason)

    def unmet(self) -> dict[str, list[str]]:
        return {d: r for d, r in self.missing.items() if r and d not in self.exempt}


def _directives(nodes: Iterable[Node], name: str) -> list[Node]:
    return [n for n in nodes if n.type == "directive" and n.attrs["name"] == name]


def _text(node: Node) -> str:
    return " ".join(n.text for n in node.walk() if n.type == "text" and n.text).strip()


def _blocks(node: Node) -> int:
    return sum(1 for n in node.walk() if n.type in ("paragraph", "list_item", "code", "table"))


def check(
    parsed: ParsedChapter,
    chapter: registry.Chapter,
    reg: registry.Registry,
    chapter_dir: Path,
    glossary: dict[str, Any] | None,
    claims: dict[str, Any] | None,
) -> StandardReport:
    rep = StandardReport()
    meta, nodes = parsed.meta, parsed.body.walk()
    exempt = meta.get("exempt") or {}
    if isinstance(exempt, dict):
        for dim, reason in exempt.items():
            if dim not in DIMENSIONS:
                rep.need("theory", f"exempt: unknown dimension {dim!r}")
            elif not isinstance(reason, str) or not reason.strip():
                rep.need(dim, "exempt: a reason is required")
            else:
                rep.exempt[dim] = reason.strip()

    _theory(rep, meta, nodes, chapter, reg)
    _prerequisites(rep, nodes, chapter)
    _glossary(rep, meta, nodes, glossary)
    _figures(rep, nodes, chapter_dir)
    examples = _examples(rep, nodes)
    _explanations(rep, nodes, examples)
    _exercises_and_solutions(rep, nodes)
    if len(_directives(nodes, "practice")) < 1:
        rep.need("practice_examples", "no :::practice (sysadmin or enterprise example)")
    for p in _directives(nodes, "practice"):
        if p.attrs["params"].get("kind") not in PRACTICE_KINDS:
            rep.need(
                "practice_examples", f"practice {p.attrs['params'].get('id')}: kind must be sysadmin or enterprise"
            )
    _cases(rep, nodes, chapter)
    alts = _directives(nodes, "alternatives")
    if not alts:
        rep.need("alternatives", "no :::alternatives")
    for a in alts:
        if not any(n.type == "table" for n in a.walk()):
            rep.need("alternatives", f"alternatives {a.attrs['params'].get('id')}: needs a trade-off table")
    if len(_directives(nodes, "misconception")) < 2:
        rep.need("misconceptions", "fewer than 2 :::misconception")
    _projects(rep, nodes, chapter, reg)
    _self_study(rep, nodes, claims)
    return rep


def _theory(rep: StandardReport, meta: dict[str, Any], nodes: list[Node], chapter: registry.Chapter, reg: Any) -> None:
    objectives = meta.get("objectives") or []
    if not isinstance(objectives, list) or len(objectives) < 2:
        rep.need("theory", "front matter needs at least 2 objectives")
    else:
        for o in objectives:
            if not isinstance(o, dict) or not o.get("id") or not o.get("text"):
                rep.need("theory", "every objective needs id and text")
            elif o.get("competency") not in chapter.competencies:
                rep.need("theory", f"objective {o['id']}: competency must be one of {', '.join(chapter.competencies)}")
    if sum(1 for n in nodes if n.type == "heading" and n.attrs["level"] == 2) < 3:
        rep.need("theory", "fewer than 3 sections (## headings)")
    if not _directives(nodes, "claim"):
        rep.need("theory", "no :::claim; mark the key technical statements")
    if not _directives(nodes, "summary"):
        rep.need("theory", "no :::summary")


def _prerequisites(rep: StandardReport, nodes: list[Node], chapter: registry.Chapter) -> None:
    recaps = {p.attrs["params"].get("chapter"): p for p in _directives(nodes, "prereq")}
    for pre in chapter.prerequisites:
        if pre not in recaps:
            rep.need("prerequisites", f"no :::prereq chapter={pre} recap")
        elif not _text(recaps[pre]):
            rep.need("prerequisites", f"prereq {pre}: the recap is empty")


def _glossary(rep: StandardReport, meta: dict[str, Any], nodes: list[Node], glossary: dict[str, Any] | None) -> None:
    terms = meta.get("terms") or []
    if not isinstance(terms, list) or not terms:
        rep.need("glossary", "front matter needs the list of terms the chapter introduces")
        return
    used = {n.attrs["term"] for n in nodes if n.type == "term"}
    for t in terms:
        entry = (glossary or {}).get(t)
        if not isinstance(entry, dict):
            rep.need("glossary", f"term {t!r} is not in the pack glossary")
            continue
        for key in ("hu", "en", "definition"):
            if not str(entry.get(key) or "").strip():
                rep.need("glossary", f"term {t!r}: glossary entry needs {key!r}")
        if t not in used:
            rep.need("glossary", f"term {t!r} is listed but never linked as [[{t}]]")


def _figures(rep: StandardReport, nodes: list[Node], chapter_dir: Path) -> None:
    figs = _directives(nodes, "figure")
    if not figs and not _directives(nodes, "viz"):
        rep.need("figures", "no :::figure or :::viz")
    for f in figs:
        p = f.attrs["params"]
        if not p.get("alt", "").strip():
            rep.need("figures", f"figure {p.get('id')}: alt text is required")
        src = p.get("src")
        if not src or not (chapter_dir / src).is_file():
            rep.need("figures", f"figure {p.get('id')}: src file not found: {src}")


def _examples(rep: StandardReport, nodes: list[Node]) -> dict[str, Node]:
    examples: dict[str, Node] = {}
    levels: list[int] = []
    for n in nodes:
        if n.type != "code" or n.attrs["lang"] != "python" or n.attrs["params"].get("runnable") == "false":
            continue
        p = n.attrs["params"]
        if p.get("starter") or p.get("solves"):
            continue  # exercise code, not an example
        if not p.get("id") or not str(p.get("level", "")).isdigit():
            rep.need("code_examples", f"line {n.line}: runnable example needs id= and level=")
            continue
        examples[p["id"]] = n
        levels.append(int(p["level"]))
    if len(examples) < 3:
        rep.need("code_examples", f"{len(examples)} runnable example(s); at least 3 are required")
    if len(set(levels)) < 2:
        rep.need("code_examples", "examples need at least 2 difficulty levels")
    if levels != sorted(levels):
        rep.need("code_examples", "example levels must not decrease")
    return examples


def _explanations(rep: StandardReport, nodes: list[Node], examples: dict[str, Node]) -> None:
    covered: dict[str, set[int]] = {}
    for e in _directives(nodes, "explain"):
        target = e.attrs["params"].get("for", "")
        if target not in examples:
            rep.need("line_explanations", f"explain for={target}: no runnable example with that id")
            continue
        lines = covered.setdefault(target, set())
        for item in (n for n in e.walk() if n.type == "list_item"):
            m = EXPLAIN_ITEM_RE.match(_text(item))
            if m:
                a = int(m.group(1))
                lines.update(range(a, int(m.group(2) or a) + 1))
    for eid, ex in examples.items():
        code_lines = (ex.text or "").split("\n")
        needed = {i for i, line in enumerate(code_lines, 1) if line.strip() and not line.strip().startswith("#")}
        missing = sorted(needed - covered.get(eid, set()))
        if missing:
            rep.need("line_explanations", f"example {eid}: lines without explanation: {_ranges(missing)}")


def _ranges(nums: list[int]) -> str:
    out, start, prev = [], nums[0], nums[0]
    for n in [*nums[1:], None]:
        if n is not None and n == prev + 1:
            prev = n
            continue
        out.append(str(start) if start == prev else f"{start}-{prev}")
        if n is not None:
            start = prev = n
    return ", ".join(out)


def _exercises_and_solutions(rep: StandardReport, nodes: list[Node]) -> None:
    exercises = _directives(nodes, "exercise")
    kinds = {e.attrs["params"].get("kind") for e in exercises}
    for e in exercises:
        if e.attrs["params"].get("kind") not in EXERCISE_KINDS:
            rep.need(
                "exercises", f"exercise {e.attrs['params'].get('id')}: kind must be one of {sorted(EXERCISE_KINDS)}"
            )
    for k in ("program", "debug"):
        if k not in kinds:
            rep.need("exercises", f"no {k} exercise")
    solutions = {s.attrs["params"].get("for"): s for s in _directives(nodes, "solution")}
    hints = {h.attrs["params"].get("for") for h in _directives(nodes, "hint")}
    for e in exercises:
        eid = e.attrs["params"].get("id")
        if eid not in hints:
            rep.need("exercises", f"exercise {eid}: no :::hint")
    checks, exams = _directives(nodes, "check"), _directives(nodes, "exam")
    if len(checks) < MIN_CHECKS:
        rep.need("quiz_exam", f"{len(checks)} :::check; at least {MIN_CHECKS} are required")
    if not exams:
        rep.need("quiz_exam", "no :::exam")
    for item in exercises + checks + exams:
        iid = item.attrs["params"].get("id")
        sol = solutions.get(iid)
        if sol is None:
            rep.need("solutions", f"{item.attrs['name']} {iid}: no :::solution")
        elif _blocks(sol) < 2:
            rep.need("solutions", f"{item.attrs['name']} {iid}: the solution needs an explanation, not just an answer")


def _cases(rep: StandardReport, nodes: list[Node], chapter: registry.Chapter) -> None:
    refs = _directives(nodes, "code-ref")
    if chapter.pack in ("U", "T") and not refs:
        rep.need("case_analysis", "case-study chapters need at least one :::code-ref")
    if chapter.cases and not refs and not _directives(nodes, "case"):
        rep.need("case_analysis", f"registry lists cases ({', '.join(chapter.cases)}); add a :::case or :::code-ref")


def _projects(rep: StandardReport, nodes: list[Node], chapter: registry.Chapter, reg: registry.Registry) -> None:
    known = {c.id: c for c in reg.chapters}
    projects = _directives(nodes, "project")
    if not projects:
        rep.need("projects", "no :::project")
    for p in projects:
        builds = p.attrs["params"].get("builds_on", "").split()
        if not builds:
            rep.need("projects", f"project {p.attrs['params'].get('id')}: builds_on is required")
        for b in builds:
            other = known.get(b)
            if other is None:
                rep.need("projects", f"project builds on unknown chapter {b}")
            elif registry.milestone_key(other.target) > registry.milestone_key(chapter.target):
                rep.need("projects", f"project builds on {b}, which is planned later ({other.target})")


def _self_study(rep: StandardReport, nodes: list[Node], claims: dict[str, Any] | None) -> None:
    for n in nodes:
        if n.type == "text" and n.text and ASK_AI_RE.search(n.text):
            rep.need("self_study", f"line {n.line}: tells the learner to ask an AI; the chapter must stand alone")
    for cid, claim in (claims or {}).items():
        evidence = claim.get("evidence") or []
        types = {e.get("type") for e in evidence if isinstance(e, dict)}
        if not types & INDEPENDENT_EVIDENCE:
            rep.need("source_verification", f"claim {cid}: no AI-independent evidence (ADR 0006)")
        for e in evidence:
            if isinstance(e, dict) and e.get("type") == "external-doc":
                excerpt = str(e.get("excerpt") or "")
                if not excerpt or not e.get("url") or not e.get("checked"):
                    rep.need("source_verification", f"claim {cid}: external-doc needs url, excerpt and checked date")
                elif hashlib.sha256(excerpt.encode("utf-8")).hexdigest() != e.get("excerpt_sha256"):
                    rep.need("source_verification", f"claim {cid}: excerpt_sha256 does not match the excerpt")
