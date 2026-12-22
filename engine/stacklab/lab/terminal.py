"""Terminal sessions shown in a chapter, replayed by QA (ADR 0029).

A ``terminal`` block is what the learner sees in a terminal: a line that
starts with ``> `` is a command, the lines under it are its output. QA types the
commands into PowerShell, in an empty folder, and compares the output. ``…``
stands for a part that differs from computer to computer; alone on a line it
stands for any number of lines. The folder it starts in is called ``tanulas``;
where that is differs from computer to computer, so a path in the output is
``…\\tanulas``.
"""

from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

from stacklab.core.parse import Node
from stacklab.lab import folder as folders
from stacklab.lab import sandbox

PROMPT = "> "
ANY = "…"


@dataclass
class Step:
    command: str
    line: int  # 1-based line in the block
    output: list[str] = field(default_factory=list)


def parse(text: str) -> list[Step]:
    steps: list[Step] = []
    for number, line in enumerate(text.rstrip("\n").split("\n"), 1):
        if line.startswith(PROMPT):
            steps.append(Step(line.removeprefix(PROMPT), number))
        elif steps:
            steps[-1].output.append(line)
        elif line.strip():
            raise ValueError(f"the block must start with a command ({PROMPT!r})")
    return steps


def command_lines(text: str) -> set[int]:
    return {s.line for s in parse(text)}


def examples(nodes: list[Node]) -> dict[str, Node]:
    """The terminal blocks of a chapter, by id."""
    return {
        n.attrs["params"]["id"]: n
        for n in nodes
        if n.type == "code" and n.attrs["lang"] == "terminal" and n.attrs["params"].get("id")
    }


def run_example(eid: str, nodes: list[Node], chapter_dir: Path) -> str:
    """Replay one terminal block. Returns what is wrong with it, or an empty text.

    ``files="lakat.py=ex3"`` saves example ex3 as lakat.py first, ``start=<name>``
    runs ``start/<name>.py``, and ``after=<id>`` types the commands of an
    earlier block first, with its files.
    """
    known = examples(nodes)
    code = {
        n.attrs["params"].get("id"): n.text or "" for n in nodes if n.type == "code" and n.attrs["lang"] == "python"
    }
    chain = [eid]
    while before := known[chain[0]].attrs["params"].get("after"):
        if before not in known or before in chain:
            return f"after={before}: no earlier terminal block with that id"
        chain.insert(0, before)
    steps = [parse(known[i].text or "") for i in chain]
    with tempfile.TemporaryDirectory(prefix="stacklab-session-", ignore_cleanup_errors=True) as tmp:
        home = Path(tmp).resolve() / "tanulas"
        home.mkdir()
        for i in chain:
            params = known[i].attrs["params"]
            if start := params.get("start"):
                script = chapter_dir / "start" / f"{start}.py"
                if not script.is_file():
                    return f"start/{start}.py not found"
                folders.build(script.read_text(encoding="utf-8"), home)
            for spec in params.get("files", "").split():
                name, _, source = spec.partition("=")
                if source not in code:
                    return f"files={spec}: no python example {source!r}"
                (home / name).parent.mkdir(parents=True, exist_ok=True)
                (home / name).write_text(code[source], encoding="utf-8", newline="\n")
        try:
            outputs = replay([s.command for part in steps for s in part], home)
        except subprocess.TimeoutExpired:
            return "timed out"
    mine = outputs[len(outputs) - len(steps[-1]) :]
    for step, actual in zip(steps[-1], mine, strict=True):
        if not matches(step.output, actual):
            return f"{PROMPT}{step.command}: expected {step.output!r}, got {actual!r}"
    return ""


def replay(commands: list[str], home: Path, timeout: float = 60.0) -> list[list[str]]:
    """The output of each command, typed one after the other into one PowerShell in ``home``."""
    mark = "#stacklab-step#"
    home = home.resolve()
    lines = ["[Console]::OutputEncoding = New-Object Text.UTF8Encoding $false", f"Set-Location -LiteralPath '{home}'"]
    for command in commands:
        lines += [f"[Console]::Out.WriteLine('{mark}')", f". {{ {command} }} | Out-Default"]
    with tempfile.TemporaryDirectory(prefix="stacklab-term-") as tmp:
        script = Path(tmp) / "session.ps1"
        script.write_text("\n".join(lines) + "\n", encoding="utf-8-sig")  # Windows PowerShell needs the BOM
        env = {**sandbox.child_env(), **folders.environment(Path(tmp)), "PATHEXT": ".COM;.EXE;.BAT;.CMD"}
        env["GIT_AUTHOR_DATE"] = env["GIT_COMMITTER_DATE"] = "2027-03-01T09:00:00+0100"  # the same hashes every time
        env["PATH"] = f"{Path(sys.executable).parent};{env.get('PATH', '')}"
        done = subprocess.run(  # noqa: S603 - commands of a chapter
            ["powershell.exe", "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-File", str(script)],  # noqa: S607
            env=env,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=timeout,
            check=False,
        )
    text = done.stdout.decode("utf-8", "replace").replace("\r\n", "\n")
    parts = text.split(mark + "\n")[1:]
    return [[line.rstrip() for line in part.strip("\n").split("\n")] if part.strip() else [] for part in parts]


def matches(expected: list[str], actual: list[str]) -> bool:
    """Compare line by line; ``…`` matches anything within a line, or any lines when it stands alone."""
    pattern = ""
    for line in "\n".join(expected).strip("\n").split("\n") if expected else []:
        if line.strip() == ANY:
            pattern += r"(?:.*\n)*?"
        else:
            pattern += ".*".join(re.escape(part) for part in line.rstrip().split(ANY)) + r"\n"
    return re.fullmatch(pattern, "".join(line + "\n" for line in actual)) is not None
