"""A pretended terminal over a small folder tree: where you stand, how a path is read, and who answers.

Nothing is run and no real folder is touched; the messages follow the wording of PowerShell and Python.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any

SOURCE = {"kind": "simulated", "label": "szimulált terminál, a gépeden semmit sem változtat"}
MAX_ITEMS = 40
SHELL, PYTHON, PROGRAM, CODE = "terminal", "python", "program", "code"


@dataclass
class State:
    dirs: set[str]
    files: dict[str, str]
    cwd: str
    steps: list[dict[str, str]] = field(default_factory=list)
    ran: str | None = None

    def resolve(self, path: str) -> str | None:
        """Where the path points from here; None above the top of the tree. Each step is kept for the reader."""
        at = self.cwd.split("/")
        self.steps = []
        for part in (p for p in re.split(r"[\\/]+", path) if p):
            if part == "..":
                at.pop()
            elif part != ".":
                at = self._real("/".join([*at, part])).split("/")
            if not at:
                self.steps.append({"part": part, "at": ""})
                return None
            self.steps.append({"part": part, "at": "/".join(at)})
        return "/".join(at)

    def _real(self, path: str) -> str:
        """The name as it is written in the tree: Windows does not tell a capital letter from a small one."""
        return next((n for n in [*self.dirs, *self.files] if n.lower() == path.lower()), path)

    def exists(self, path: str | None) -> bool:
        return path is not None and (path in self.dirs or path in self.files)

    def listing(self, path: str) -> list[str]:
        def inside(names: Any) -> list[str]:
            return sorted(n.rsplit("/", 1)[1] for n in names if "/" in n and n.rsplit("/", 1)[0] == path)

        return inside(self.dirs) + inside(self.files)


def shown(path: str, slash: str = "\\") -> str:
    return "…" + slash + path.replace("/", slash)


def _missing(command: str, path: str | None) -> tuple[str, str]:
    if path is None:
        return "Ennél kijjebb az ábra mappafája már nem megy.", SHELL
    return f"{command} : Cannot find path '{shown(path)}' because it does not exist.", SHELL


def _python(state: State, args: list[str]) -> tuple[str, str]:
    if not args:
        return "Fájlnév nélkül a Python párbeszédes módja indulna el; az ábrán ez nem működik.", PYTHON
    if args[0] == "--version":
        return "Python 3.12", PYTHON
    path = state.resolve(args[0])
    if path is None or path not in state.files:
        where = shown(path or args[0], "\\\\")
        return f"python: can't open file '{where}': [Errno 2] No such file or directory", PYTHON
    state.ran = path
    out = state.files[path]
    return out, CODE if re.search(r"^\w+Error: ", out, re.M) else PROGRAM


def _change(state: State, name: str, args: list[str]) -> tuple[str, str]:
    """mkdir, copy, move, ren"""
    need = 1 if name == "mkdir" else 2
    if len(args) < need:
        return f"{name} : hiányzik {'a név' if need == 1 else 'valamelyik név'} a parancs után.", SHELL
    source = state.resolve(args[0])
    if name == "mkdir":
        if state.exists(source):
            return f"mkdir : An item with the specified name {shown(source or '')} already exists.", SHELL
        if source is None or source.rsplit("/", 1)[0] not in state.dirs:
            return _missing(name, source)
        state.dirs.add(source)
        return f"    Directory: {shown(source.rsplit('/', 1)[0])}\n\nd-----    {source.rsplit('/', 1)[1]}", SHELL
    if source is None or source not in state.files:
        return _missing(name, source)
    if name == "ren":
        target: str | None = f"{source.rsplit('/', 1)[0]}/{args[1]}"
    else:
        target = state.resolve(args[1])
        if target in state.dirs:
            target = f"{target}/{source.rsplit('/', 1)[1]}"
    if target is None or target.rsplit("/", 1)[0] not in state.dirs:
        return _missing(name, target)
    state.files[target] = state.files[source]
    if name != "copy" and target != source:
        del state.files[source]
    return "", SHELL


def _answer(state: State, name: str, args: list[str]) -> tuple[str, str]:
    if name == "pwd":
        return f"Path\n----\n{shown(state.cwd)}", SHELL
    if name in ("cd", "dir") and len(plain := [a for a in args if a.lower() != "-name"]) > 1:
        return f"{name} : A positional parameter cannot be found that accepts argument '{plain[1]}'.", SHELL
    if name == "cd":
        target = state.resolve(args[0]) if args else state.cwd
        if target not in state.dirs:
            return _missing("cd", target)
        state.cwd = target
        return "", SHELL
    if name == "dir":
        target = state.resolve(plain[0]) if plain else state.cwd
        return ("\n".join(state.listing(target)), SHELL) if target in state.dirs else _missing("dir", target)
    if name in ("mkdir", "copy", "move", "ren"):
        return _change(state, name, args)
    if name == "python":
        return _python(state, args)
    text = f"{name} : The term '{name}' is not recognized as the name of a cmdlet, function, script file, "
    return text + "or operable program.", SHELL


def run(dirs: list[str], files: dict[str, str], cwd: str, line: str) -> dict[str, Any]:
    """One typed line: the answer, who gave it, how the path was read, and the tree afterwards."""
    state = State(set(dirs[:MAX_ITEMS]), dict(list(files.items())[:MAX_ITEMS]), cwd)
    words = [quoted or plain for quoted, plain in re.findall(r'"([^"]*)"|(\S+)', line)]
    output, who = _answer(state, words[0].lower(), words[1:]) if words else ("", SHELL)
    return {
        "source": SOURCE,
        "output": output,
        "who": who,
        "steps": state.steps,
        "cwd": state.cwd,
        "ran": state.ran,
        "dirs": sorted(state.dirs),
        "files": state.files,
    }
