"""Build the JSON payloads the web reader renders: library, chapter, assets."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from tanoda import registry
from tanoda.config import Config
from tanoda.core import coderef, loader
from tanoda.core.parse import Node, parse_chapter
from tanoda.core.validate import load_claims, load_glossary

ASSET_SUFFIXES = {".svg", ".png", ".jpg", ".jpeg", ".webp", ".json", ".csv", ".txt"}


@dataclass
class Library:
    root: Path
    config: Config
    reg: registry.Registry

    @classmethod
    def load(cls, root: Path, config: Config) -> Library:
        return cls(root, config, registry.load(root / "content"))

    def sources(self) -> dict[str, loader.ChapterSource]:
        return {s.chapter.id: s for s in loader.find_chapters(self.reg, self.config.pack_roots)}

    def overview(self) -> dict[str, Any]:
        sources = self.sources()
        statuses = {s.chapter.id: s for s in registry.compute(self.reg, self.config.pack_roots, level="v0.2")}
        packs: list[dict[str, Any]] = []
        for pack_id, pack in self.reg.packs.items():
            chapters = []
            for c in (c for c in self.reg.chapters if c.pack == pack_id):
                st = statuses[c.id]
                chapters.append(
                    {
                        "id": c.id,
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
        return {"packs": packs, "dimensions": dims}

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
            "glossary": {t: _jsonable(glossary[t]) for t in sorted(used) if t in glossary},
            "claims": {k: _jsonable(v) for k, v in claims.items()},
            "code_refs": self._code_refs(nodes),
            "checks": sorted(p.stem for p in (src.dir / "checks").glob("*.py") if "_wrong_" not in p.stem)
            if (src.dir / "checks").is_dir()
            else [],
            "qa": qa,
            "registry": {"hu": src.chapter.hu, "en": src.chapter.en, "prerequisites": list(src.chapter.prerequisites)},
        }

    def _code_refs(self, nodes: list[Node]) -> dict[str, Any]:
        out: dict[str, Any] = {}
        for n in nodes:
            if n.type != "directive" or n.attrs["name"] != "code-ref":
                continue
            p = n.attrs["params"]
            repo = p.get("repo", "tanoda")
            root = self.root if repo == "tanoda" else self.config.repos.get(repo)
            key = str(n.line)
            if root is None:
                out[key] = {"error": f"a(z) {repo} forrás nincs beállítva a helyi konfigurációban"}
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
        if target.relative_to(base).parts[0] in ("checks",):
            return None
        return target

    def check_source(self, cid: str, exercise: str) -> str | None:
        src = self.sources().get(cid)
        if src is None:
            return None
        parsed = parse_chapter(src.file.read_text(encoding="utf-8"))
        for n in parsed.body.walk():
            if n.type == "directive" and n.attrs["name"] == "exercise" and n.attrs["params"].get("id") == exercise:
                name = n.attrs["params"].get("check")
                f = src.dir / "checks" / f"{name}.py"
                return f.read_text(encoding="utf-8") if name and f.is_file() else None
        return None


def _jsonable(value: Any) -> Any:
    return json.loads(json.dumps(value, default=str, ensure_ascii=False))
