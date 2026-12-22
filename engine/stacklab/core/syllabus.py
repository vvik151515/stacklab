"""The syllabus: which chapter teaches which construct (ADR 0012)."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import yaml

from stacklab import registry
from stacklab.core import constructs


@dataclass
class Syllabus:
    introduces: dict[str, tuple[str, ...]]

    def taught_by(self, construct: str) -> str | None:
        return next((cid for cid, items in self.introduces.items() if construct in items), None)

    def available(self, cid: str, reg: registry.Registry) -> set[str]:
        """Constructs the chapter may use: its own and those of every chapter it depends on."""
        out: set[str] = set(self.introduces.get(cid, ()))
        for a in reg.ancestors(cid):
            out.update(self.introduces.get(a, ()))
        return out


def load(content_root: Path, reg: registry.Registry | None = None) -> Syllabus:
    """The public syllabus, and what the private packs in ``reg`` introduce."""
    path = content_root / "syllabus.yaml"
    extra = dict(reg.introduces) if reg else {}
    if not path.is_file():
        return Syllabus(extra)
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if data.get("schema") != 1:
        raise ValueError("unsupported syllabus schema")
    return Syllabus({str(k): tuple(v or ()) for k, v in (data.get("introduces") or {}).items()} | extra)


def validate(syl: Syllabus, reg: registry.Registry) -> list[str]:
    problems = []
    known = {c.id for c in reg.chapters}
    owner: dict[str, str] = {}
    for cid, items in syl.introduces.items():
        if cid not in known:
            problems.append(f"syllabus: unknown chapter {cid}")
        for c in items:
            if not constructs.is_known(c):
                problems.append(f"syllabus {cid}: unknown construct {c!r}")
            if c in owner:
                problems.append(f"syllabus: {c} is introduced by both {owner[c]} and {cid}")
            owner.setdefault(c, cid)
    return problems
