"""Build the JSON payloads the web reader renders: library, chapter, assets."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from stacklab import registry
from stacklab.config import Config
from stacklab.core import coderef, constructs, files, loader, returning, syllabus
from stacklab.core.names import names
from stacklab.core.parse import Node, parse_chapter
from stacklab.core.validate import load_claims, load_glossary
from stacklab.lab import table
from stacklab.lab.checks import is_sample, stdin_of
from stacklab.learning import planning, puzzle
from stacklab.qa import review

ASSET_SUFFIXES = {".svg", ".png", ".jpg", ".jpeg", ".webp", ".json", ".csv", ".txt"}


@dataclass
class Library:
    root: Path
    config: Config
    reg: registry.Registry
    _texts: dict[str, tuple[Any, dict[str, Any]]] = field(default_factory=dict, repr=False)

    @classmethod
    def load(cls, root: Path, config: Config) -> Library:
        return cls(root, config, registry.load(root / "content", config.pack_roots))

    def sources(self) -> dict[str, loader.ChapterSource]:
        return {s.chapter.id: s for s in loader.find_chapters(self.reg, self.config.pack_roots)}

    def overview(self) -> dict[str, Any]:
        sources = self.sources()
        statuses = {s.chapter.id: s for s in registry.compute(self.reg, self.config.pack_roots, level="v0.2")}
        packs: list[dict[str, Any]] = []
        stations = self.reg.stations()
        for pack_id, pack in self.reg.packs.items():
            chapters = []
            for c in (c for c in self.reg.chapters if c.pack == pack_id):
                st = statuses[c.id]
                chapters.append(
                    {
                        "id": c.id,
                        "number": self._number(c.id),
                        "stage": self._stage_id(c.id),
                        "station": stations.get(c.id),
                        "hu": c.hu,
                        "en": c.en,
                        "target": c.target,
                        "prerequisites": list(c.prerequisites),
                        "available": c.id in sources,
                        "states": {k: v.value for k, v in st.states.items()},
                    }
                )
            packs.append(
                {
                    "id": pack_id,
                    "hu": pack.get("hu", pack_id),
                    "en": pack.get("en", pack_id),
                    "private": pack.get("visibility") == "private",
                    "chapters": chapters,
                }
            )
        dims = [{"id": d.id, "hu": d.hu, "en": d.en, "required_from": d.required_from} for d in self.reg.dimensions]
        stages = [
            {
                "id": s.id,
                "hu": s.hu,
                "en": s.en,
                "goal": s.goal,
                "outcomes": s.outcomes,
                "project": s.project,
                "chapters": list(s.chapters),
            }
            for s in self.reg.stages
        ]
        route = [{"id": r.id, "hu": r.hu, "en": r.en, "goal": r.goal} for r in self.reg.route]
        threads = [{"id": t.id, "hu": t.hu, "en": t.en, "chapters": list(t.chapters)} for t in self.reg.threads]
        return {"packs": packs, "dimensions": dims, "stages": stages, "threads": threads, "route": route}

    def _stage_id(self, cid: str) -> str | None:
        stage = self.reg.stage_of(cid)
        return stage.id if stage else None

    def _number(self, cid: str) -> int | None:
        return self.reg.number(cid)

    def _path_info(self, cid: str, sources: dict[str, loader.ChapterSource]) -> dict[str, Any]:
        """Number, stage, what the chapter teaches, its prerequisites and its place in a program thread."""
        syl = syllabus.load(self.root / "content", self.reg)
        stage = self.reg.stage_of(cid)
        known = {c.id: c for c in self.reg.chapters}
        out: dict[str, Any] = {
            "number": self._number(cid),
            "available": sorted(sources),
            "stage": {"id": stage.id, "hu": stage.hu} if stage else None,
            "introduces": [{"id": c, "label": constructs.label(c)} for c in syl.introduces.get(cid, ())],
            "prerequisites": sorted(
                (
                    {"id": p, "number": self._number(p), "hu": known[p].hu, "available": p in sources}
                    for p in known[cid].prerequisites
                    if p in known
                ),
                key=lambda x: x["number"] or 0,
            ),
            "thread": None,
        }
        found = self.reg.thread_of(cid)
        if found:
            thread, previous = found
            name = f"{thread.id}.py"
            mine = sources[cid].dir / "projects" / name
            prev_file = sources[previous].dir / "projects" / name if previous in sources else None
            out["thread"] = {
                "id": thread.id,
                "hu": thread.hu,
                "item": f"project-{thread.id}",
                "previous": previous,
                "previous_number": self._number(previous) if previous else None,
                "start": prev_file.read_text(encoding="utf-8") if prev_file and prev_file.is_file() else None,
                "reference": mine.read_text(encoding="utf-8") if mine.is_file() else None,
                "chapters": [{"id": c, "number": self._number(c)} for c in thread.chapters],
            }
        return out

    def text(self, cid: str) -> dict[str, Any] | None:
        """The parsed text alone, which is all that measuring the learner needs.

        It is kept until the file changes: every measurement reads all chapters.
        """
        src = self.sources().get(cid)
        if src is None:
            return None
        stat = src.file.stat()
        key = (src.file, stat.st_mtime_ns, stat.st_size)
        if cid not in self._texts or self._texts[cid][0] != key:
            parsed = parse_chapter(src.file.read_text(encoding="utf-8"))
            text = {"id": cid, "meta": _jsonable(parsed.meta), "body": parsed.body.to_dict(), "hu": src.chapter.hu}
            self._texts[cid] = (key, text)
        return self._texts[cid][1]

    def chapter(self, cid: str) -> dict[str, Any] | None:
        src = self.sources().get(cid)
        if src is None:
            return None
        parsed = parse_chapter(src.file.read_text(encoding="utf-8"))
        nodes = parsed.body.walk()
        glossary = load_glossary(src.dir.parent) or {}
        used = {n.attrs["term"] for n in nodes if n.type == "term"} | set(parsed.meta.get("terms") or [])
        claims = load_claims(src.dir, lambda *a: None) or {}
        status_file = src.dir / "qa" / "status.json"
        qa = json.loads(status_file.read_text(encoding="utf-8")) if status_file.is_file() else None
        if qa is not None:
            qa["current"] = qa.get("content_hash") == registry.content_hash(src.dir)
        return {
            "id": cid,
            "pack": src.chapter.pack,
            "meta": _jsonable(parsed.meta),
            "body": parsed.body.to_dict(),
            "names": names(nodes),
            "trials": self._trials(cid, src, nodes),
            "recalls": returning.shown(nodes, self.reg, self.config.pack_roots),
            "puzzles": [
                p["id"] for n in nodes if (p := n.attrs.get("params") or {}) and self._puzzle(cid, src, nodes, n)
            ],
            "glossary": {t: _jsonable(glossary[t]) for t in sorted(used) if t in glossary},
            "claims": {k: _jsonable(v) for k, v in claims.items()},
            "code_refs": self._code_refs(nodes),
            "checks": sorted(p.stem for p in (src.dir / "checks").glob("*.py") if not is_sample(p))
            if (src.dir / "checks").is_dir()
            else [],
            "check_inputs": _check_inputs(src.dir / "checks"),
            "qa": qa,
            "verification": review.verification(src.dir),
            "registry": {"hu": src.chapter.hu, "en": src.chapter.en, "prerequisites": list(src.chapter.prerequisites)},
            "path": self._path_info(cid, self.sources()),
        }

    def _trials(self, cid: str, src: loader.ChapterSource, nodes: list[Node]) -> dict[str, Any]:
        """Tasks for which the learner can write test cases, with what a case consists of."""
        out = {}
        for n in nodes:
            p = n.attrs.get("params") or {}
            if n.type != "directive" or n.attrs["name"] not in ("exercise", "exam", "project") or not p.get("check"):
                continue
            if p.get("data") or p.get("place") == "folder":
                continue
            reference, starter = self._programs(cid, src, nodes, p)
            words = {x.text for x in n.walk() if x.type == "inline_code"}
            told = frozenset(w.partition("(")[0] for w in words if w)
            given = files.shown(nodes, p["id"])
            if shape := planning.form(reference, starter, told, given, p.get("wording") == "own"):
                out[p["id"]] = shape
        return out

    def files(self, src: loader.ChapterSource, item: str) -> dict[str, bytes]:
        """The ``file`` blocks of one task."""
        return files.given(parse_chapter(src.file.read_text(encoding="utf-8")).body.walk(), item) if item else {}

    def _programs(self, cid: str, src: loader.ChapterSource, nodes: list[Node], p: dict[str, str]) -> tuple[str, str]:
        """The sample solution and the starting code of a task, or of the task it follows."""
        if p.get("thread"):
            f = src.dir / "projects" / f"{p['thread']}.py"
            return (f.read_text(encoding="utf-8") if f.is_file() else ""), ""
        code: dict[tuple[str, str], str] = {}
        for n in nodes:
            q = n.attrs.get("params") or {}
            if n.type == "code" and n.attrs.get("lang") == "python" and not q.get("alt"):
                for key in ("solves", "starter"):
                    if q.get(key):
                        code[key, q[key]] = n.text or ""
            elif n.type == "directive" and n.attrs["name"] == "solution":  # an exam shows its solution as an example
                shown = [x.text or "" for x in n.walk() if x.type == "code" and x.attrs.get("lang") == "python"]
                if shown:
                    code.setdefault(("solves", q.get("for", "")), shown[-1])
        reference = code.get(("solves", p["id"]), "")
        starter = code.get(("starter", p["id"])) or code.get(("solves", p.get("follows", "-")))
        if starter is None:  # an empty editor: only the names the task itself gives can be filled in
            told = {x.text for n in nodes if (n.attrs.get("params") or {}).get("id") == p["id"] for x in n.walk()}
            starter = "\n".join(f"{k} = {v!r}" for k, v in planning.values_of(reference).items() if k in told)
        return reference, starter

    def planning_task(self, cid: str, exercise: str) -> tuple[dict[str, Any], str, list[str]] | None:
        """The form of a test case, the sample solution and the known wrong ones; None if there is no such task."""
        src, p = self.exercise(cid, exercise)
        if src is None or not p.get("check"):
            return None
        nodes = parse_chapter(src.file.read_text(encoding="utf-8")).body.walk()
        shape = self._trials(cid, src, nodes).get(exercise)
        if shape is None:
            return None
        return shape, self._programs(cid, src, nodes, p)[0], planning.wrong_programs(src.dir / "checks", p["check"])

    def _puzzle(
        self, cid: str, src: loader.ChapterSource, nodes: list[Node], n: Node
    ) -> tuple[str, dict[str, Any]] | None:
        """The sample solution of a programming task, and the same in mixed pieces."""
        p = n.attrs.get("params") or {}
        if n.type != "directive" or n.attrs["name"] != "exercise" or p.get("kind") not in ("program", "modify"):
            return None
        if not p.get("check") or p.get("place") == "folder":
            return None
        reference, starter = self._programs(cid, src, nodes, p)
        wrong = planning.wrong_programs(src.dir / "checks", p["check"])
        made = puzzle.make(reference, starter, wrong, p["id"])
        return (reference, made) if made else None

    def puzzle(self, cid: str, exercise: str) -> tuple[str, dict[str, Any]] | None:
        found = self._found(cid, exercise)
        return self._puzzle(cid, *found) if found else None

    def trace_table(self, cid: str, tid: str) -> tuple[table.Table, list[list[str | None]]] | None:
        """A table to fill in, with the right values from a real run of its example."""
        found = self._found(cid, tid)
        if found is None or found[2].attrs.get("name") != "trace":
            return None
        src, nodes, n = found
        return table.of(n, nodes, src.dir)

    def _found(self, cid: str, item: str) -> tuple[loader.ChapterSource, list[Node], Node] | None:
        src = self.sources().get(cid)
        if src is None:
            return None
        nodes = parse_chapter(src.file.read_text(encoding="utf-8")).body.walk()
        n = next((n for n in nodes if n.type == "directive" and n.attrs["params"].get("id") == item), None)
        return (src, nodes, n) if n else None

    def _code_refs(self, nodes: list[Node]) -> dict[str, Any]:
        out: dict[str, Any] = {}
        for n in nodes:
            if n.type != "directive" or n.attrs["name"] != "code-ref":
                continue
            p = n.attrs["params"]
            repo = p.get("repo", "stacklab")
            root = self.root if repo == "stacklab" else self.config.repos.get(repo)
            key = str(n.line)
            if root is None:
                out[key] = {"error": f"ez a forrás nincs beállítva a helyi konfigurációban: {repo}"}
                continue
            try:
                snip = coderef.resolve(root, p.get("path", ""), p.get("symbol"), p.get("lines"))
            except coderef.CodeRefError as exc:
                out[key] = {"error": str(exc)}
                continue
            out[key] = {
                "repo": repo,
                "path": snip.path,
                "start": snip.start,
                "end": snip.end,
                "text": snip.text,
                "stale": snip.sha256 != p.get("sha256"),
            }
        return out

    def asset(self, cid: str, rel: str) -> Path | None:
        """A file inside the chapter folder, never outside it, and never its QA or check files."""
        src = self.sources().get(cid)
        if src is None:
            return None
        base = src.dir.resolve()
        target = (base / rel).resolve()
        if not target.is_relative_to(base) or target.suffix.lower() not in ASSET_SUFFIXES or not target.is_file():
            return None
        if target.relative_to(base).parts[0] in ("checks", "start"):
            return None
        return target

    def check_source(self, cid: str, exercise: str) -> str | None:
        src, p = self.exercise(cid, exercise)
        f = src.dir / "checks" / f"{p.get('check')}.py" if src else None
        return f.read_text(encoding="utf-8") if f and p.get("check") and f.is_file() else None

    def start_script(self, cid: str, exercise: str) -> str | None:
        """The script that builds the starting folder of an exercise (ADR 0029)."""
        src, p = self.exercise(cid, exercise)
        f = src.dir / "start" / f"{p.get('start')}.py" if src else None
        return f.read_text(encoding="utf-8") if f and p.get("start") and f.is_file() else None

    def exercise(self, cid: str, exercise: str) -> tuple[loader.ChapterSource | None, dict[str, str]]:
        """The chapter and the attributes of one exercise, exam or project; an empty dictionary if there is none."""
        src = self.sources().get(cid)
        if src is None:
            return None, {}
        parsed = parse_chapter(src.file.read_text(encoding="utf-8"))
        for n in parsed.body.walk():
            if (
                n.type == "directive"
                and n.attrs["name"] in ("exercise", "exam", "project")
                and n.attrs["params"].get("id") == exercise
            ):
                return src, dict(n.attrs["params"])
        return src, {}


def _check_inputs(checks_dir: Path) -> dict[str, str]:
    """The sample keyboard input (``STDIN = "..."``) of each check file, read without running it."""
    out: dict[str, str] = {}
    if not checks_dir.is_dir():
        return out
    for path in sorted(checks_dir.glob("*.py")):
        if is_sample(path):
            continue
        if stdin := stdin_of(path.read_text(encoding="utf-8")):
            out[path.stem] = stdin
    return out


def _jsonable(value: Any) -> Any:
    return json.loads(json.dumps(value, default=str, ensure_ascii=False))
