"""Local configuration, kept OUTSIDE the repository.

Default location: ``<repo>/../config.local.toml`` (override with
``$STACKLAB_CONFIG``). Example::

    [packs]
    # pack id -> directory containing that pack's chapter folders
    U = "private/agent-case/chapters"

    [repos]
    # name -> source tree that code-ref repo=<name> reads (read-only)
    ua = "../AI"

    [paths]
    userdata = "userdata"
    devnotes = "private/dev"   # optional: HANDOVER.md for `stacklab status`

Relative paths are resolved against the config file's directory. Without a
config file, only the public packs inside the repository are used.
"""

from __future__ import annotations

import os
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

PUBLIC_PACKS_DIR = Path("content") / "packs"


@dataclass
class Config:
    repo_root: Path
    config_file: Path | None
    pack_roots: dict[str, Path] = field(default_factory=dict)
    userdata: Path | None = None
    devnotes: Path | None = None
    repos: dict[str, Path] = field(default_factory=dict)  # read-only source trees for code-ref repo=


def find_config_file(repo_root: Path) -> Path | None:
    env = os.environ.get("STACKLAB_CONFIG")
    candidate = Path(env) if env else repo_root.parent / "config.local.toml"
    return candidate if candidate.is_file() else None


def load_config(repo_root: Path) -> Config:
    repo_root = repo_root.resolve()
    cfg_file = find_config_file(repo_root)
    cfg = Config(repo_root=repo_root, config_file=cfg_file)

    public = repo_root / PUBLIC_PACKS_DIR
    if public.is_dir():
        for pack_dir in sorted(p for p in public.iterdir() if p.is_dir()):
            cfg.pack_roots[pack_dir.name] = pack_dir

    if cfg_file is not None:
        data = tomllib.loads(cfg_file.read_text(encoding="utf-8"))
        base = cfg_file.parent
        for pack, rel in data.get("packs", {}).items():
            path = (base / rel).resolve()
            if _is_inside(path, repo_root):
                raise ValueError(
                    f"pack {pack!r} from local config points inside the repository: private packs must live outside it"
                )
            cfg.pack_roots[pack] = path
        for name, rel in data.get("repos", {}).items():
            if name == "stacklab":
                raise ValueError("repo name 'stacklab' is reserved for this repository")
            cfg.repos[name] = (base / rel).resolve()
        userdata = data.get("paths", {}).get("userdata")
        if userdata:
            ud = (base / userdata).resolve()
            if _is_inside(ud, repo_root):
                raise ValueError("userdata must live outside the repository")
            cfg.userdata = ud
        devnotes = data.get("paths", {}).get("devnotes")
        if devnotes:
            dn = (base / devnotes).resolve()
            if _is_inside(dn, repo_root):
                raise ValueError("devnotes must live outside the repository")
            cfg.devnotes = dn
    return cfg


def _is_inside(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
    except ValueError:
        return False
    return True
