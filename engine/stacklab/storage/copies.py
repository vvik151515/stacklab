"""Local clones of the repository, kept in the learner-data folder (ADR 0007).

**Stable channel.** The copy the learner learns from runs a release tag, not
the development checkout, so unfinished work never reaches the learner.
``stacklab stable update`` moves it to the newest release tag and never
backwards. It shares the learner's data with the development checkout.

**Practice copies.** ``stacklab lab create`` makes a clone to experiment in,
for example at the commit before a fix, while the original keeps working.
Each copy has its own data folder, so practice never touches the learner's
progress.

Clones, not worktrees: a worktree shares refs with the original repository,
so a ``branch -D`` or ``reset`` in it would reach the original. Push is
disabled in every clone.

Layout, under the learner-data folder::

    stable/repo/                  the clone, at a release tag
    stable/config.local.toml      the same packs and learner data as the original
    labs/<name>/repo/             a practice clone
    labs/<name>/config.local.toml its own data folder: labs/<name>/userdata
"""

from __future__ import annotations

import json
import re
import shutil
import socket
import subprocess
from pathlib import Path
from typing import Any

from stacklab.config import Config

PORT = 8765  # where the learning app listens
MIN_STABLE = (0, 3, 0)  # the first release that ships the stable channel
NAME = re.compile(r"^[a-z0-9][a-z0-9-]{0,39}$")
TAG = re.compile(r"^v(\d+)\.(\d+)\.(\d+)$")
MARK = ".stacklab-copy.json"


class CopyError(RuntimeError):
    pass


# starting the app never needs the network: the environment was installed before
OFFLINE_RUN = ("uv", "run", "--frozen", "--offline", "--no-dev", "--project")


def _git(*args: str, cwd: Path) -> str:
    r = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, encoding="utf-8", check=False)
    if r.returncode != 0:
        raise CopyError(f"git {' '.join(args)}: {(r.stderr or r.stdout).strip()}")
    return r.stdout.strip()


def userdata(cfg: Config, root: Path) -> Path:
    return (cfg.userdata or (root.parent / "userdata")).resolve()


def _toml_path(p: Path) -> str:
    return json.dumps(p.resolve().as_posix())  # a JSON string is a valid TOML basic string


def _write_config(dest: Path, cfg: Config, data_dir: Path) -> None:
    lines = ["# Written by stacklab; edits are overwritten by the next update.", "[packs]"]
    lines += [f"{k} = {_toml_path(v)}" for k, v in sorted(cfg.pack_roots.items()) if not _is_public(v, cfg)]
    lines += ["", "[repos]"] + [f"{k} = {_toml_path(v)}" for k, v in sorted(cfg.repos.items())]
    lines += ["", "[paths]", f"userdata = {_toml_path(data_dir)}", ""]
    dest.write_text("\n".join(lines), encoding="utf-8")


def _is_public(path: Path, cfg: Config) -> bool:
    """Public packs come from the clone itself, at its own version."""
    try:
        path.resolve().relative_to(cfg.repo_root.resolve())
    except ValueError:
        return False
    return True


def _clone(source: Path, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    # no hardlinks: the learner-data folder may be on another drive, where they fail ("Improper link")
    _git("clone", "--quiet", "--no-hardlinks", "--no-checkout", str(source), str(dest), cwd=dest.parent)
    _git("remote", "set-url", "--push", "origin", "DISABLED", cwd=dest)


# --- stable channel --------------------------------------------------------------------


def releases(source: Path) -> list[str]:
    """Release tags of the source repository, newest first; none in a downloaded release, which has no history."""
    if not (source / ".git").exists():
        return []
    tags = [t for t in _git("tag", "--list", "v*", cwd=source).splitlines() if TAG.match(t)]
    return sorted(tags, key=_version, reverse=True)


def _version(tag: str) -> tuple[int, int, int]:
    m = TAG.match(tag)
    if not m:
        raise CopyError(f"ez nem egy kiadás címkéje: {tag}")
    return int(m.group(1)), int(m.group(2)), int(m.group(3))


def stable_dir(cfg: Config, root: Path) -> Path:
    return userdata(cfg, root) / "stable"


def stable_status(cfg: Config, root: Path) -> dict[str, Any]:
    repo = stable_dir(cfg, root) / "repo"
    installed = None
    if (repo / ".git").exists():
        installed = _git("describe", "--tags", "--exact-match", cwd=repo) if _has_head(repo) else None
    available = [t for t in releases(root) if _version(t) >= MIN_STABLE]
    return {"path": str(repo), "installed": installed, "newest": available[0] if available else None}


def _has_head(repo: Path) -> bool:
    return (
        subprocess.run(
            ["git", "rev-parse", "-q", "--verify", "HEAD"], cwd=repo, capture_output=True, check=False
        ).returncode
        == 0
    )


def update_stable(cfg: Config, root: Path, build: bool = True) -> dict[str, Any]:
    """Move the stable copy to the newest release tag (never backwards), then install and build it."""
    available = [t for t in releases(root) if _version(t) >= MIN_STABLE]
    if not available:
        floor = "v{}.{}.{}".format(*MIN_STABLE)
        raise CopyError(f"még nincs olyan kiadás, amelyből stabil példány készülhet (legalább {floor} kell)")
    tag = available[0]
    base = stable_dir(cfg, root)
    repo = base / "repo"
    before = None
    if not (repo / ".git").exists():
        _clone(root, repo)
    else:
        before = _git("describe", "--tags", "--exact-match", cwd=repo) if _has_head(repo) else None
        if before and TAG.match(before) and _version(before) > _version(tag):
            raise CopyError(f"a stabil példány változata {before}, ez újabb, mint a {tag}; régebbire nem lép vissza")
        if _git("status", "--porcelain", "--untracked-files=no", cwd=repo):
            raise CopyError(f"a stabil példányban helyi módosítás van; azt a mappát nem szabad szerkeszteni ({repo})")
        # forced: the source decides what a release tag means, also after its history was rewritten
        _git("fetch", "--quiet", "--tags", "--force", "origin", cwd=repo)
    _git("-c", "advice.detachedHead=false", "checkout", "--quiet", tag, cwd=repo)
    _write_config(base / "config.local.toml", cfg, userdata(cfg, root))
    if build:
        try:
            _install(repo)
        except CopyError:
            if before and before != tag:  # leave a copy that still starts
                _git("-c", "advice.detachedHead=false", "checkout", "--quiet", before, cwd=repo)
                _install(repo)
            raise
    return {"tag": tag, "before": before, "path": str(repo)}


def is_running(port: int = PORT) -> bool:
    """Whether something answers on the learning app's port."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.5)
        return s.connect_ex(("127.0.0.1", port)) == 0


def pending_release(cfg: Config, root: Path) -> str | None:
    """The newest release, if a stable copy is installed and older than that."""
    st = stable_status(cfg, root)
    installed, newest = st["installed"], st["newest"]
    if not installed or not newest or not TAG.match(installed):
        return None
    return str(newest) if _version(newest) > _version(installed) else None


type Step = tuple[list[str], list[str] | None]  # a command, and what to try when it fails


def _install(repo: Path) -> None:
    """The Python environment and the web build of the copy."""
    _run_steps([(["uv", "sync", "--frozen", "--no-dev", "--offline"], ["uv", "sync", "--frozen", "--no-dev"])], repo)
    build_web(repo)


def build_web(root: Path) -> None:
    """The page the browser loads, from its source; needs Node.js."""
    quiet = ["--no-audit", "--no-fund", "--no-update-notifier"]
    packages: Step = (["npm", "ci", "--offline", *quiet], ["npm", "ci", "--prefer-offline", *quiet])
    _run_steps([packages, (["npm", "run", "build"], None)], root / "web")


def web_is_built(root: Path) -> bool:
    """Whether there is a page, and it is not older than its source (after a ``git pull``, for example)."""
    page = root / "web" / "dist" / "index.html"
    if not page.is_file():
        return False
    built = page.stat().st_mtime
    source = [root / "web" / "package-lock.json", *(root / "web" / "src").rglob("*")]
    return all(p.stat().st_mtime <= built for p in source if p.is_file())


def _run_steps(steps: list[Step], cwd: Path) -> None:
    """Each step first runs offline, from the local caches. The internet is used only for a package that is missing."""
    for cmd, fallback in steps:
        exe = shutil.which(cmd[0])  # npm is npm.cmd on Windows; resolving it avoids a shell
        if exe is None:
            raise CopyError(f"nincs telepítve: {cmd[0]}. Kiadásonként egyszer kell, a webes felület elkészítéséhez")
        r = subprocess.run([exe, *cmd[1:]], cwd=cwd, capture_output=True, text=True, check=False)
        if r.returncode != 0 and fallback:
            r = subprocess.run([exe, *fallback[1:]], cwd=cwd, capture_output=True, text=True, check=False)
        if r.returncode != 0:
            raise CopyError(
                f"ez a parancs nem sikerült: {' '.join(cmd)} (mappa: {cwd})\n{(r.stderr or r.stdout).strip()[-1500:]}"
            )


def command_name(repo: Path) -> str:
    """The CLI of a copy: releases before the rename to StackLab (ADR 0015) call it `tanoda`."""
    return "stacklab" if (repo / "engine" / "stacklab").is_dir() else "tanoda"


def learn_command(cfg: Config, root: Path) -> tuple[list[str], Path, str]:
    """What `stacklab learn` runs: the stable copy when it is installed and built, otherwise this checkout.

    ``python -m`` instead of the command: a running ``stacklab.exe`` is locked on Windows, and uv could not
    update the environment while the app is open.
    """
    repo = stable_dir(cfg, root) / "repo"
    if (repo / "web" / "dist" / "index.html").is_file() and _has_head(repo):
        tag = _git("describe", "--tags", "--always", cwd=repo)
        return (
            [*OFFLINE_RUN, str(repo), "python", "-m", f"{command_name(repo)}.cli", "serve", "--open"],
            repo,
            f"a stabil példány, {tag}",
        )
    return (
        [*OFFLINE_RUN, str(root), "python", "-m", "stacklab.cli", "serve", "--open"],
        root,
        "ez a mappa (stabil példány még nincs)",
    )


# --- practice copies -------------------------------------------------------------------


def labs_dir(cfg: Config, root: Path) -> Path:
    return userdata(cfg, root) / "labs"


def _lab(cfg: Config, root: Path, name: str) -> Path:
    if not NAME.match(name):
        raise CopyError(
            "a gyakorlómásolat neve 1-40 kisbetű, számjegy vagy kötőjel lehet, és betűvel vagy számjeggyel kezdődik"
        )
    return labs_dir(cfg, root) / name


def create_lab(cfg: Config, root: Path, name: str, at: str = "HEAD") -> dict[str, Any]:
    base = _lab(cfg, root, name)
    if base.exists():
        raise CopyError(f"már van {name} nevű gyakorlómásolat ({base})")
    commit = _git("rev-parse", "--verify", f"{at}^{{commit}}", cwd=root)
    repo = base / "repo"
    try:
        _clone(root, repo)
        _git("-c", "advice.detachedHead=false", "checkout", "--quiet", "-b", "lab", commit, cwd=repo)
        (base / "userdata").mkdir()
        _write_config(base / "config.local.toml", cfg, base / "userdata")
        (base / MARK).write_text(json.dumps({"name": name, "at": at, "commit": commit}, indent=2), encoding="utf-8")
    except Exception:
        shutil.rmtree(base, ignore_errors=True)
        raise
    return {"name": name, "path": str(repo), "commit": commit[:12], "at": at, "command": command_name(repo)}


def list_labs(cfg: Config, root: Path) -> list[dict[str, Any]]:
    d = labs_dir(cfg, root)
    out = []
    for mark in sorted(d.glob(f"*/{MARK}")) if d.is_dir() else []:
        info = json.loads(mark.read_text(encoding="utf-8"))
        repo = mark.parent / "repo"
        changed = len(_git("status", "--porcelain", cwd=repo).splitlines())
        out.append({**info, "path": str(repo), "changed_files": changed, "commit": info["commit"][:12]})
    return out


def _info(cfg: Config, root: Path, name: str) -> tuple[Path, dict[str, Any]]:
    base = _lab(cfg, root, name)
    mark = base / MARK
    if not mark.is_file():
        raise CopyError(f"nincs {name} nevű gyakorlómásolat")
    return base, json.loads(mark.read_text(encoding="utf-8"))


def diff_lab(cfg: Config, root: Path, name: str) -> str:
    """Everything changed since the starting commit: commits made in the lab and uncommitted edits."""
    base, info = _info(cfg, root, name)
    repo = base / "repo"
    _git("add", "--intent-to-add", "--all", cwd=repo)  # new files show in the diff too
    return _git("diff", info["commit"], cwd=repo)


def reset_lab(cfg: Config, root: Path, name: str) -> dict[str, Any]:
    """Back to the starting commit; the lab's own data folder is kept."""
    base, info = _info(cfg, root, name)
    repo = base / "repo"
    _git("reset", "--quiet", "--hard", info["commit"], cwd=repo)
    _git("clean", "-fdq", cwd=repo)
    return {"name": name, "commit": info["commit"][:12]}


def remove_lab(cfg: Config, root: Path, name: str) -> str:
    base, _ = _info(cfg, root, name)
    labs = labs_dir(cfg, root).resolve()
    if base.resolve().parent != labs:
        raise CopyError(f"nem törlöm: {base} nem közvetlenül a gyakorlómásolatok mappájában van ({labs})")
    shutil.rmtree(base, onexc=_writable)
    return str(base)


def _writable(func: Any, path: str, _exc: Any) -> None:
    """Git marks its object files read-only; Windows will not delete those otherwise."""
    Path(path).chmod(0o700)
    func(path)
