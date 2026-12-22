"""Locate chapter folders in public and private pack roots."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from stacklab import registry

CHAPTER_FILE = "chapter.md"


@dataclass
class ChapterSource:
    chapter: registry.Chapter
    dir: Path

    @property
    def file(self) -> Path:
        return self.dir / CHAPTER_FILE


def find_chapters(reg: registry.Registry, pack_roots: dict[str, Path]) -> list[ChapterSource]:
    """Registered chapters whose folder exists, in registry order."""
    out = []
    for c in reg.chapters:
        root = pack_roots.get(c.pack)
        if root is not None and (root / c.id).is_dir():
            out.append(ChapterSource(c, root / c.id))
    return out


def unregistered_folders(reg: registry.Registry, pack_roots: dict[str, Path]) -> list[Path]:
    """Folders in a pack root that look like chapters but are not in the registry."""
    known = {c.id for c in reg.chapters}
    stray = []
    for pack, root in pack_roots.items():
        if not root.is_dir():
            continue
        for d in sorted(p for p in root.iterdir() if p.is_dir()):
            if d.name.startswith(pack) and d.name not in known:
                stray.append(d)
    return stray
