"""Chapter standards 1 and 2 (docs/authoring/chapter-standard.md): structural completeness checks.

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

from stacklab import registry
from stacklab.core import constructs, returning, syllabus
from stacklab.core.parse import Node, ParsedChapter

INDEPENDENT_EVIDENCE = frozenset({"external-doc", "external-data", "hand", "run", "code"})
EXERCISE_KINDS = frozenset({"program", "modify", "debug", "predict", "parsons", "design"})
PRACTICE_KINDS = frozenset({"sysadmin", "enterprise"})
EXPLAIN_ITEM_RE = re.compile(r"^L(\d+)(?:-(\d+))?:")
MIN_WORDS = 3  # an explanation shorter than this only names the line
SENTENCE_END_RE = re.compile(r"[.!?…][\"”)]*\s*$")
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
    "ladder",
    "self_study",
    "source_verification",
)
UNCHECKED_EXAMS = ("design", "analysis")  # answered in words, so only the learner can judge the answer
MIN_CHECKS = 5


@dataclass
class StandardReport:
    missing: dict[str, list[str]] = field(default_factory=lambda: {d: [] for d in DIMENSIONS})
    exempt: dict[str, str] = field(default_factory=dict)
    advice: list[str] = field(default_factory=list)  # worth a look, but the topic decides (ADR 0032)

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
    syl: syllabus.Syllabus | None = None,
) -> StandardReport:
    rep = StandardReport()
    level = parsed.meta.get("standard", 1)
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
    new = (syl or syllabus.Syllabus({})).introduces.get(chapter.id, ())
    _explanations(rep, nodes, examples, frozenset(new), naming=chapter.id not in BEFORE_ADR_30)
    _exercises_and_solutions(rep, nodes)
    if level >= 2:
        _objective_links(rep, nodes, meta)
        _hint_ladder(rep, nodes)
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
        rep.advice.append("no :::alternatives: is there no other way worth weighing?")
    for a in alts:
        if not any(n.type == "table" for n in a.walk()):
            rep.need("alternatives", f"alternatives {a.attrs['params'].get('id')}: needs a trade-off table")
    if len(_directives(nodes, "misconception")) < 2:
        rep.need("misconceptions", "fewer than 2 :::misconception")
    _projects(rep, nodes, chapter, reg)
    _self_study(rep, nodes, claims)
    if level >= 2:
        _taught_before(rep, nodes, chapter, reg, syl or syllabus.Syllabus({}))
        _concepts(rep, nodes, chapter, syl or syllabus.Syllabus({}))
        _ladder(rep, nodes)
        reworked = chapter.id not in NOT_REWORKED
        if chapter.id not in WITHOUT_TRIES:
            _tries(rep, nodes, 2 if reworked else MAX_CONCEPTS_WITHOUT_TRY)
        if reworked:
            _thinking(rep, nodes)
            _judging(rep, nodes, chapter, reg)
        _thread(rep, nodes, chapter, reg, chapter_dir)
    return rep


# --- chapter standard 2 (ADR 0012) ----------------------------------------------

CONCEPT_PARTS = ("Milyen problémát old meg?", "Hogyan működik?")
MORE_PARTS = ("Mire használjuk?", "Miről ismered fel?", "Mire figyelj?")  # what the topic needs of these (ADR 0032)
WORKED_PARTS = ("A feladat", "Terv", "Megvalósítás", "Ellenőrzés")
LADDER = ("guided", "independent", "transfer")
TRY = "try"  # a short checked task between two explanations (ADR 0022)
MAX_CONCEPTS_WITHOUT_TRY = 3  # two since ADR 0031
CUE = "Miről ismered fel?"  # what in a task tells that this tool is needed (ADR 0031)
MIN_CHOICES = 2
JUDGING = "P8"  # teaches how two working programs are judged; later chapters build on it (ADR 0037)
MANY_PROGRAMS = 5  # a chapter with this many written programs is about programming, not only about reading a protocol
# Chapters that are not reworked for ADR 0031 yet keep the rules they were written with. The lists only shrink.
NOT_REWORKED = frozenset({"U1"})
BEFORE_ADR_30 = ("U1",)
WITHOUT_TRIES = ("U1",)


def _labels(node: Node) -> list[str]:
    """Bold text that opens a paragraph, for every paragraph inside the node."""
    out = []
    for p in (n for n in node.walk() if n.type == "paragraph"):
        inline = [c for n in p.children for c in (n.children if n.type == "inline" else [n])]
        first = next((c for c in inline if not (c.type == "text" and not (c.text or "").strip())), None)
        if first is not None and first.type == "strong":
            out.append(_text(first))
    return out


def code_constructs(nodes: list[Node]) -> dict[str, list[str]]:
    """Construct -> where it is used, for every Python block that parses."""
    found: dict[str, list[str]] = {}
    for n in nodes:
        if n.type != "code" or n.attrs["lang"] != "python":
            continue
        p = n.attrs["params"]
        where = p.get("id") or (f"starter {p['starter']}" if p.get("starter") else "") or f"line {n.line}"
        if p.get("solves"):
            where = f"solution {p['solves']}"
        try:
            used = constructs.used(n.text or "")
        except SyntaxError:
            continue  # broken on purpose (a debug exercise) or not Python
        for c in used:
            found.setdefault(c, []).append(str(where))
    return found


def _taught_before(
    rep: StandardReport, nodes: list[Node], chapter: registry.Chapter, reg: registry.Registry, syl: syllabus.Syllabus
) -> None:
    allowed = syl.available(chapter.id, reg)
    for c, where in sorted(code_constructs(nodes).items()):
        if c in allowed:
            continue
        teacher = syl.taught_by(c)
        if teacher is None:
            hint = "no chapter teaches it (content/syllabus.yaml)"
        elif teacher in reg.path and chapter.id in reg.path and reg.path.index(teacher) > reg.path.index(chapter.id):
            hint = f"it is taught later, in {teacher}"
        else:
            hint = f"it is taught in {teacher}, which is not a prerequisite"
        rep.need(
            "prerequisites",
            f"{constructs.label(c)} ({c}) is used in {', '.join(sorted(set(where))[:3])} but not taught yet: {hint}",
        )


def _concepts(rep: StandardReport, nodes: list[Node], chapter: registry.Chapter, syl: syllabus.Syllabus) -> None:
    concepts = _directives(nodes, "concept")
    if len(concepts) < 2:
        rep.need("theory", f"{len(concepts)} :::concept; at least 2 are required")
    covered: set[str] = set()
    for c in concepts:
        cid = c.attrs["params"].get("id")
        covered.update(c.attrs["params"].get("covers", "").split())
        labels = _labels(c)
        for part in CONCEPT_PARTS:
            if part not in labels:
                rep.need("theory", f"concept {cid}: missing the part **{part}**")
        if not set(MORE_PARTS) & set(labels):
            rep.need("theory", f"concept {cid}: needs at least one of {', '.join(f'**{p}**' for p in MORE_PARTS)}")
    for construct in syl.introduces.get(chapter.id, ()):
        if construct not in covered:
            rep.need("theory", f"{constructs.label(construct)} ({construct}) is new here but no :::concept covers it")


def _ladder(rep: StandardReport, nodes: list[Node]) -> None:
    order = {id(n): i for i, n in enumerate(nodes)}
    worked = _directives(nodes, "worked")
    if not worked:
        rep.need("ladder", "no :::worked example (the thinking from problem to program)")
    for w in worked:
        labels = _labels(w)
        for part in WORKED_PARTS:
            if part not in labels:
                rep.need("ladder", f"worked {w.attrs['params'].get('id')}: missing the part **{part}**")
    tasks = _directives(nodes, "exercise")
    exercises = [e for e in tasks if e.attrs["params"].get("ladder") != TRY]
    first: dict[str, int] = {}
    for e in exercises:
        p = e.attrs["params"]
        rung = p.get("ladder")
        if rung not in LADDER:
            rep.need("ladder", f"exercise {p.get('id')}: ladder must be one of {', '.join((TRY, *LADDER))}")
            continue
        first.setdefault(rung, order[id(e)])
        if rung == "guided" and not any(
            n.type == "ordered_list" or (n.type == "code" and n.attrs["params"].get("starter")) for n in e.walk()
        ):
            rep.need("ladder", f"exercise {p.get('id')}: a guided exercise needs numbered steps or starter code")
    for rung in LADDER:
        if rung not in first:
            rep.need("ladder", f"no {rung} exercise")
    present = [first[r] for r in LADDER if r in first]
    if present != sorted(present):
        rep.need("ladder", "exercises must go from guided to independent to transfer")
    examples = [order[id(n)] for n in nodes if n.type == "code" and n.attrs["params"].get("level")]
    # a try answered in words (where is this data now?) needs no program to imitate
    coding = [e for e in tasks if e.attrs["params"].get("kind") not in ("predict", "design")]
    if coding and examples and min(examples) > min(order[id(e)] for e in coding):
        rep.need("ladder", "the first exercise comes before any example: show it first")
    if worked and exercises and order[id(worked[0])] > min(order[id(e)] for e in exercises):
        rep.need("ladder", "the first exercise comes before the worked example")


def _tries(rep: StandardReport, nodes: list[Node], most: int = MAX_CONCEPTS_WITHOUT_TRY) -> None:
    """New concepts are used at once: no long run of explanations without something to do in between.

    A task is the usual way. A prediction, or an example whose values can be changed on the spot, does it too.
    """
    run: list[str] = []
    for n in nodes:
        name = n.attrs["name"] if n.type == "directive" else ""
        if name == "concept":
            run.append(str(n.attrs["params"].get("id")))
            if len(run) == most + 1:
                rep.need("ladder", f"{len(run)} concepts in a row with nothing to do in between: {', '.join(run)}")
        elif name in ("exercise", "prediction") or (n.type == "code" and n.attrs["params"].get("vary")):
            run = []


def _thinking(rep: StandardReport, nodes: list[Node]) -> None:
    """From following a program to planning one's own (ADR 0031): recognise the tool, change a program, repair it,
    write one, compare solutions, and cope with a requirement that changes.

    A tool must be recognised, so a concept that covers a construct says how. The rest is advice: a topic that has
    no second good solution should not invent one (ADR 0032)."""
    for c in _directives(nodes, "concept"):
        if c.attrs["params"].get("covers") and CUE not in _labels(c):
            rep.need("theory", f"concept {c.attrs['params'].get('id')}: missing the part **{CUE}**")
    exercises = {e.attrs["params"].get("id"): e.attrs["params"] for e in _directives(nodes, "exercise")}
    if not any(p.get("kind") == "modify" for p in exercises.values()):
        rep.advice.append("no modify exercise (a working program that has to do something else)")
    choices = [c for c in _directives(nodes, "check") if c.attrs["params"].get("kind") == "choose"]
    if len(choices) < MIN_CHOICES:
        rep.advice.append(f"{len(choices)} :::check kind=choose (which tool fits?); {MIN_CHOICES} are usual")
    if not any(p.get("follows") or p.get("place") == "folder" for p in exercises.values()):
        rep.advice.append("no exercise with follows=<id>: the learner's own solution under a changed requirement")
    if not any(n.type == "code" and n.attrs["params"].get("solves") and n.attrs["params"].get("alt") for n in nodes):
        rep.advice.append("no second solution to compare (python solves=<id> alt=<name>)")


def _judging(rep: StandardReport, nodes: list[Node], chapter: registry.Chapter, reg: registry.Registry) -> None:
    """Once the five viewpoints are taught, programs that work are judged too, not only those that fail (ADR 0037)."""
    written = [n for n in nodes if n.type == "code" and n.attrs["lang"] == "python" and n.attrs["params"].get("solves")]
    later = chapter.id == JUDGING or JUDGING in reg.ancestors(chapter.id)
    if later and len(returning.recalling(nodes)) < returning.MIN_TASKS:
        rep.advice.append(f"fewer than {returning.MIN_TASKS} tasks with recalls=: what does this chapter bring back?")
    if later and len(written) >= MANY_PROGRAMS and not _directives(nodes, "compare"):
        rep.advice.append("no :::compare: two working programs, and which one takes the next change better")


def _thread(
    rep: StandardReport, nodes: list[Node], chapter: registry.Chapter, reg: registry.Registry, chapter_dir: Path
) -> None:
    found = reg.thread_of(chapter.id)
    if found is None:
        return
    thread, previous = found
    projects = [p for p in _directives(nodes, "project") if p.attrs["params"].get("thread") == thread.id]
    if not projects:
        rep.need("projects", f"the chapter is part of the {thread.id} program: needs :::project thread={thread.id}")
        return
    if previous and previous not in projects[0].attrs["params"].get("builds_on", "").split():
        rep.need("projects", f"project {projects[0].attrs['params'].get('id')}: must build on {previous}")
    if thread.form != "python":
        rep.need("projects", f"the {thread.id} program is a folder of files; its checks are not built yet (ADR 0020)")
    elif not (chapter_dir / "projects" / f"{thread.id}.py").is_file():
        rep.need("projects", f"projects/{thread.id}.py is missing: the program as it stands after this chapter")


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
    code = [n for n in nodes if n.type == "code"]
    drawn = [n for n in code if n.attrs["lang"] == "plan" or {"flow", "memory"} & n.attrs["params"].keys()]
    if not figs and not drawn and not _directives(nodes, "viz"):
        rep.need("figures", "no :::figure, :::viz, plan block, flow=open or memory=open example")
    for f in figs:
        p = f.attrs["params"]
        if not p.get("alt", "").strip():
            rep.need("figures", f"figure {p.get('id')}: alt text is required")
        src = p.get("src")
        if not src or not (chapter_dir / src).is_file():
            rep.need("figures", f"figure {p.get('id')}: src file not found: {src}")


def _is_example(n: Node) -> bool:
    """A runnable Python block or a terminal session (ADR 0029)."""
    if n.type != "code" or n.attrs["params"].get("runnable") == "false":
        return False
    return n.attrs["lang"] in ("python", "terminal")


def _examples(rep: StandardReport, nodes: list[Node]) -> dict[str, Node]:
    examples: dict[str, Node] = {}
    levels: list[int] = []
    for n in nodes:
        if not _is_example(n):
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


def _explanations(
    rep: StandardReport, nodes: list[Node], examples: dict[str, Node], new: frozenset[str], naming: bool = True
) -> None:
    """Every example is explained in whole sentences, and the first use of everything new by name.

    Until ADR 0032 every line had to be covered. That made explanations out of lines that say it all themselves.
    ``naming``: an item such as "The end." is refused (ADR 0030)."""
    covered: dict[str, set[int]] = {}
    for e in _directives(nodes, "explain"):
        target = e.attrs["params"].get("for", "")
        if target not in examples:
            rep.need("line_explanations", f"explain for={target}: no runnable example with that id")
            continue
        lines = covered.setdefault(target, set())
        for item in (n for n in e.walk() if n.type == "list_item"):
            m = EXPLAIN_ITEM_RE.match(_text(item))
            said = _text(item)[m.end() :].strip() if m else ""
            if m and not SENTENCE_END_RE.search(said):
                rep.need(
                    "line_explanations",
                    f"example {target}: {m.group(0)} is not a whole sentence; explain lines that belong together"
                    " in one item (L4-6:)",
                )
            elif m and naming and len(said.split()) < MIN_WORDS:
                rep.need(
                    "line_explanations",
                    f"example {target}: {m.group(0)} {said} only names the line; say why it is there, or explain it"
                    " with its neighbours (L4-6:)",
                )
            if m:
                a = int(m.group(1))
                lines.update(range(a, int(m.group(2) or a) + 1))
    met: set[str] = set()
    for eid, ex in examples.items():
        if eid not in covered:
            rep.need("line_explanations", f"example {eid}: no :::explain says what to notice in it")
            continue
        if ex.attrs["lang"] != "python":
            continue
        try:
            at = constructs.first_lines(ex.text or "")
        except SyntaxError:
            continue  # shows the error on purpose
        for c in sorted(new & set(at) - met):
            if at[c] not in covered[eid]:
                rep.need(
                    "line_explanations",
                    f"example {eid}: line {at[c]} is the first use of {constructs.label(c)}, without explanation",
                )
        met |= set(at)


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
    seen: dict[str, dict[str, str]] = {}
    for e in exercises:
        p = e.attrs["params"]
        if before := p.get("follows"):
            if before not in seen or not seen[before].get("check") or seen[before].get("place") == "folder":
                rep.need("exercises", f"exercise {p.get('id')}: follows={before} is not an earlier checked exercise")
            if not p.get("check"):
                rep.need("exercises", f"exercise {p.get('id')}: a task that follows another needs check=")
        seen[p.get("id", "")] = p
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
    for x in exams:
        p = x.attrs["params"]
        if not p.get("check") and p.get("kind") not in UNCHECKED_EXAMS:
            rep.need("quiz_exam", f"exam {p.get('id')}: needs check= (or kind={'|'.join(UNCHECKED_EXAMS)}: no program)")
    for item in exercises + checks + exams:
        iid = item.attrs["params"].get("id")
        sol = solutions.get(iid)
        if sol is None:
            rep.need("solutions", f"{item.attrs['name']} {iid}: no :::solution")
        elif _blocks(sol) < 2:
            rep.need("solutions", f"{item.attrs['name']} {iid}: the solution needs an explanation, not just an answer")


MIN_HINTS = 2


def _hint_ladder(rep: StandardReport, nodes: list[Node]) -> None:
    """Graded hints: each exercise has at least two, from a direction to a concrete step, before the solution."""
    levels: dict[str, list[int]] = {}
    for h in _directives(nodes, "hint"):
        p = h.attrs["params"]
        levels.setdefault(p.get("for", ""), []).append(int(p["level"]) if p.get("level", "").isdigit() else 0)
    for e in _directives(nodes, "exercise") + _directives(nodes, "project"):
        eid = e.attrs["params"].get("id", "")
        got = levels.get(eid, [])
        needed = 1 if e.attrs["params"].get("ladder") == TRY else MIN_HINTS
        if 0 < len(got) < needed:
            rep.need("exercises", f"exercise {eid}: {len(got)} hint level(s); at least {needed} are required")
        if got and got != list(range(1, len(got) + 1)):
            rep.need("exercises", f"exercise {eid}: hint levels must be 1, 2, ... in order (got {got})")


def _objective_links(rep: StandardReport, nodes: list[Node], meta: dict[str, Any]) -> None:
    """Every check, exercise and exam names the objectives it measures, and every objective is measured (ADR 0011)."""
    known = [str(o.get("id")) for o in (meta.get("objectives") or []) if isinstance(o, dict)]
    measured: set[str] = set()
    for name, dim in (
        ("check", "quiz_exam"),
        ("exam", "quiz_exam"),
        ("exercise", "exercises"),
        ("prediction", None),
        ("project", None),
    ):
        for item in _directives(nodes, name):
            iid = item.attrs["params"].get("id")
            ids = item.attrs["params"].get("objective", "").split()
            if not ids and dim:
                rep.need(dim, f"{name} {iid}: objective= is required (the objective ids it measures)")
            for oid in ids:
                if oid not in known:
                    rep.need(dim or "quiz_exam", f"{name} {iid}: unknown objective {oid!r}")
            measured.update(ids)
    alone = {
        oid
        for name in ("exercise", "project")
        for item in _directives(nodes, name)
        if item.attrs["params"].get("place") == "folder" and item.attrs["params"].get("ladder") != "guided"
        for oid in item.attrs["params"].get("objective", "").split()
    }
    for o in meta.get("objectives") or []:
        if isinstance(o, dict) and o.get("own_work") and str(o.get("id")) not in alone:
            rep.need("exercises", f"objective {o.get('id')}: own_work needs a place=folder task that is not guided")
    for oid in known:
        if oid not in measured:
            rep.need("quiz_exam", f"objective {oid} is not measured by any check, exercise, exam or prediction")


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
    stage = reg.closes_stage(chapter.id)
    if stage and not any(p.attrs["params"].get("check") and not p.attrs["params"].get("thread") for p in projects):
        rep.need(
            "projects",
            f"the chapter closes the stage {stage.id}: needs an independent program, "
            "a :::project with check=<file> and without thread=",
        )
    hinted = {h.attrs["params"].get("for") for h in _directives(nodes, "hint")}
    solved = {s.attrs["params"].get("for") for s in _directives(nodes, "solution")}
    for p in projects:
        pid = p.attrs["params"].get("id")
        thread, check = p.attrs["params"].get("thread"), p.attrs["params"].get("check")
        if thread or check:
            # the text says what the program must do; how to split it up is in the hints (ADR 0018)
            if not check:
                rep.need(
                    "projects", f"project {pid}: check=<file> is required, so the learner can verify their own program"
                )
            if pid not in hinted or pid not in solved:
                rep.need("projects", f"project {pid}: needs :::hint and :::solution with a possible design")
        builds = p.attrs["params"].get("builds_on", "").split()
        found = reg.thread_of(chapter.id)
        starts_thread = found is not None and found[1] is None and p.attrs["params"].get("thread") == found[0].id
        if not builds and not starts_thread:
            rep.need("projects", f"project {p.attrs['params'].get('id')}: builds_on is required")
        for b in builds:
            other = known.get(b)
            if other is None:
                rep.need("projects", f"project builds on unknown chapter {b}")
            elif reg.stages and b in reg.path and reg.path.index(b) > reg.path.index(chapter.id):
                rep.need("projects", f"project builds on {b}, which comes later in the learning path")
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
