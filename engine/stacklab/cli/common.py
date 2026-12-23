"""What the commands share: the repository to work on, and the course in it."""

from __future__ import annotations

import argparse
import subprocess
from dataclasses import dataclass
from functools import cached_property
from pathlib import Path

from stacklab import registry
from stacklab.config import Config, load_config
from stacklab.core import loader

type Commands = argparse._SubParsersAction[argparse.ArgumentParser]


def _is_stacklab_repo(path: Path) -> bool:
    return (path / "content" / "registry.yaml").is_file() and (path / "engine" / "stacklab").is_dir()


def repo_root() -> Path:
    """The StackLab repository to work on.

    The git work tree of the current folder wins when it is a StackLab repository
    (a lab copy, for example); otherwise the repository this package was
    installed from, so the command also works from any other folder.
    """
    proc = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=False)
    if proc.returncode == 0 and _is_stacklab_repo(Path(proc.stdout.strip())):
        return Path(proc.stdout.strip())
    installed = Path(__file__).resolve().parents[3]
    return installed if _is_stacklab_repo(installed) else Path.cwd()


@dataclass(frozen=True)
class Course:
    """The course as this machine sees it: the public chapters, and the private packs of the local configuration."""

    root: Path

    @classmethod
    def here(cls) -> Course:
        return cls(repo_root())

    @cached_property
    def config(self) -> Config:
        return load_config(self.root)

    @cached_property
    def reg(self) -> registry.Registry:
        return registry.load(self.content, self.config.pack_roots)

    @cached_property
    def public(self) -> registry.Registry:
        """Without the private packs: a public chapter must not rely on one (ADR 0028)."""
        return registry.load(self.content)

    @property
    def content(self) -> Path:
        return self.root / "content"

    @property
    def userdata(self) -> Path:
        return self.config.userdata or (self.root.parent / "userdata")

    def chapters(self) -> dict[str, loader.ChapterSource]:
        """The chapters that have a folder."""
        return {s.chapter.id: s for s in loader.find_chapters(self.reg, self.config.pack_roots)}
