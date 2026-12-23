"""The three places of Git side by side: working folder, staging area, commits.

A model with one text per file. It follows the real commands for these cases;
``tests/test_viz.py`` runs the same lines in a real repository and compares.
"""

from __future__ import annotations

import hashlib
import shlex
from dataclasses import dataclass, field
from typing import Any

Files = dict[str, str]
KNOWN = "git status, git add, git commit -m, git diff, git log --oneline, git restore, git revert, del"


class Refused(Exception):
    """The command changes nothing; the text is the answer."""


@dataclass
class Board:
    work: Files
    index: Files
    commits: list[dict[str, Any]] = field(default_factory=list)

    @property
    def head(self) -> Files:
        return dict(self.commits[-1]["files"]) if self.commits else {}

    def texts(self) -> set[str]:
        kept = {text for c in self.commits for text in c["files"].values()}
        return kept | set(self.work.values()) | set(self.index.values())

    def record(self, message: str) -> str:
        parent = self.commits[-1]["id"] if self.commits else ""
        seed = "\0".join([parent, message, *(f"{k}\1{v}" for k, v in sorted(self.index.items()))])
        new = hashlib.sha1(seed.encode(), usedforsecurity=False).hexdigest()[:7]
        changed = len(_changed(self.head, self.index))
        root = "" if self.commits else " (root-commit)"
        self.commits.append({"id": new, "message": message, "files": dict(self.index)})
        return f"[main{root} {new}] {message}\n {changed} file{'s' if changed != 1 else ''} changed"

    def find(self, name: str) -> int:
        """The place of a commit named as HEAD, HEAD~2 or by the start of its id."""
        base, _, back = name.partition("~")
        if base == "HEAD" and (back.isdecimal() or "~" not in name):
            at = len(self.commits) - 1 - int(back or 0)
            if at >= 0:
                return at
        found = [i for i, c in enumerate(self.commits) if len(name) >= 4 and c["id"].startswith(name)]
        if len(found) != 1:
            raise Refused(f"fatal: bad revision '{name}'")
        return found[0]


def _changed(old: Files, new: Files) -> list[str]:
    return sorted(name for name in old.keys() | new.keys() if old.get(name) != new.get(name))


def status(b: Board) -> str:
    """As ``git status --short`` prints it: first the staging area, then the working folder."""

    def mark(old: Files, new: Files, name: str) -> str:
        if old.get(name) == new.get(name):
            return " "
        return "A" if name not in old else "D" if name not in new else "M"

    tracked = sorted(b.head.keys() | b.index.keys())
    rows = [(mark(b.head, b.index, n) + (mark(b.index, b.work, n) if n in b.index else " "), n) for n in tracked]
    rows += [("??", n) for n in sorted(b.work.keys() - b.index.keys())]
    return "\n".join(f"{code} {name}" for code, name in rows if code != "  ")


def _add(b: Board, names: list[str]) -> str:
    if not names:
        raise Refused("Nothing specified, nothing added.")
    for name in sorted(b.work.keys() | b.index.keys()) if names == ["."] else names:
        if name in b.work:
            b.index[name] = b.work[name]
        elif name in b.index:
            del b.index[name]
        else:
            raise Refused(f"fatal: pathspec '{name}' did not match any files")
    return ""


def _commit(b: Board, args: list[str]) -> str:
    if len(args) != 2 or args[0] != "-m" or not args[1].strip():
        raise Refused('Az ábrában az üzenetet is itt kell megadni: git commit -m "Mit tesz a változás"')
    if b.index == b.head:
        waiting = status(b)
        if not waiting:
            raise Refused("nothing to commit, working tree clean")
        if all(row.startswith("??") for row in waiting.splitlines()):
            raise Refused('nothing added to commit but untracked files present (use "git add" to track)')
        raise Refused('no changes added to commit (use "git add")')
    return b.record(args[1])


def _diff(b: Board, args: list[str]) -> str:
    if args not in ([], ["--staged"]):
        raise Refused("Az ábra ezt a kettőt ismeri: git diff és git diff --staged.")
    old, new = (b.head, b.index) if args else (b.index, {n: t for n, t in b.work.items() if n in b.index})
    out = []
    for name in _changed(old, new):
        out.append(
            f"--- {'a/' + name if name in old else '/dev/null'}\n+++ {'b/' + name if name in new else '/dev/null'}"
        )
        out += [f"-{old[name]}"] * (name in old) + [f"+{new[name]}"] * (name in new)
    return "\n".join(out)


def _restore(b: Board, args: list[str]) -> str:
    options = [a for a in args if a.startswith("--")]
    names = [a for a in args if not a.startswith("--")]
    if not names:
        raise Refused("fatal: you must specify path(s) to restore")
    if options and not (len(options) == 1 and (options[0] == "--staged" or options[0].startswith("--source="))):
        raise Refused("Az ábra a --staged és a --source=… kapcsolót ismeri, egyszerre egyet.")
    source, target = b.index, b.work
    if options == ["--staged"]:
        if not b.commits:
            raise Refused("fatal: could not resolve HEAD")
        source, target = b.head, b.index
    elif options:
        source = b.commits[b.find(options[0].partition("=")[2])]["files"]
    for name in names:
        if name not in source and name not in (b.index if options else {}):
            raise Refused(f"error: pathspec '{name}' did not match any file(s) known to git")
    for name in names:
        if name in source:
            target[name] = source[name]
        else:
            target.pop(name, None)
    return ""


def _revert(b: Board, args: list[str]) -> str:
    names = [a for a in args if a != "--no-edit"]
    if len(names) != 1:
        raise Refused("Egy commitot nevezz meg, például: git revert HEAD~1")
    at = b.find(names[0])
    after, before = b.commits[at]["files"], b.commits[at - 1]["files"] if at else {}
    touched = _changed(before, after)
    dirty = b.index != b.head or any(b.work.get(n) != b.index.get(n) for n in touched)
    if dirty:
        raise Refused(
            "error: your local changes would be overwritten by revert.\n"
            "hint: commit your changes or stash them to proceed."
        )
    clash = [n for n in touched if b.head.get(n) != after.get(n)]
    if clash:
        raise Refused(
            f"CONFLICT (content): {clash[0]}\nA fájl azóta újra megváltozott, ezért a Git nem tudja egyedül eldönteni,"
            " mi maradjon. Az ábra itt visszalép; az ütközések feloldása későbbi téma."
        )
    for name in touched:
        for place in (b.index, b.work):
            if name in before:
                place[name] = before[name]
            else:
                place.pop(name, None)
    message, again = b.commits[at]["message"], 'Revert "'
    if message.startswith(again) and not message.startswith(again * 2):
        return b.record(f'Reapply "{message.removeprefix(again)}')  # as Git itself says it since 2.43
    return b.record(f'Revert "{message}"')


def _run(b: Board, line: str) -> str:
    try:
        words = shlex.split(line)
    except ValueError:
        raise Refused("Nincs lezárva egy idézőjel.") from None
    if words[:1] == ["del"] and len(words) == 2:
        if words[1] not in b.work:
            raise Refused(f"Cannot find path '{words[1]}' because it does not exist.")
        del b.work[words[1]]
        return ""
    if words[:1] != ["git"] or len(words) < 2:
        raise Refused(f"Az ábra ezeket a parancsokat ismeri: {KNOWN}")
    name, args = words[1], words[2:]
    if name == "status":
        return status(b) or ("nothing to commit, working tree clean" if "--short" not in args else "")
    if name == "log":
        if not b.commits:
            raise Refused("fatal: your current branch 'main' does not have any commits yet")
        return "\n".join(f"{c['id']} {c['message']}" for c in reversed(b.commits))
    commands = {"add": _add, "commit": _commit, "diff": _diff, "restore": _restore, "revert": _revert}
    if name not in commands:
        raise Refused(f"Az ábra ezeket a parancsokat ismeri: {KNOWN}")
    return commands[name](b, args)


def run(work: Files, index: Files, commits: list[dict[str, Any]], line: str) -> dict[str, Any]:
    """The state after one command, and the texts that are nowhere any more."""
    b = Board(dict(work), dict(index), [dict(c) for c in commits])
    before, ok = b.texts(), True
    try:
        output = _run(b, line)
    except Refused as exc:
        b, output, ok = Board(dict(work), dict(index), [dict(c) for c in commits]), str(exc), False
    return {
        "work": b.work,
        "index": b.index,
        "commits": b.commits,
        "output": output,
        "ok": ok,
        "status": status(b),
        "lost": sorted(before - b.texts()),
    }
