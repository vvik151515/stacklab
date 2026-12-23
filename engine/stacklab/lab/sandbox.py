"""Run Python code in a fresh, isolated interpreter.

Each run gets an empty temporary folder, a minimal environment, ``python -I``
(no user site, no PYTHONPATH, no current-folder imports) and a timeout. This
is enough for learning code on the learner's own machine. It is not a
security boundary against hostile code: the code runs with the learner's own
permissions.
"""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import time
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

MAX_OUTPUT = 64_000
MAX_WRITTEN = 12  # files shown after a run
MAX_FILE = 20_000  # characters shown of one file


@dataclass
class RunResult:
    exit_code: int | None  # None: stopped by the timeout
    stdout: str
    stderr: str
    seconds: float
    written: list[dict[str, Any]] = field(default_factory=list)  # files the program made, changed or deleted

    @property
    def timed_out(self) -> bool:
        return self.exit_code is None


def child_env() -> dict[str, str]:
    keep = ("PATH", "SYSTEMROOT", "WINDIR", "TEMP", "TMP", "COMSPEC")
    env = {k: os.environ[k] for k in keep if k in os.environ}
    env.update({"PYTHONIOENCODING": "utf-8", "PYTHONHASHSEED": "0", "PYTHONUTF8": "1"})
    return env


def _clip(text: str, limit: int = MAX_OUTPUT) -> str:
    if len(text) <= limit:
        return text
    return text[:limit] + f"\n… (output cut at {limit} characters)"


def _look(root: Path, placed: Mapping[str, bytes]) -> list[dict[str, Any]]:
    """What is different in the folder after the run."""
    now = {p.relative_to(root).as_posix(): p for p in sorted(root.rglob("*")) if p.is_file()}
    out: list[dict[str, Any]] = []
    for name, path in now.items():
        if "__pycache__" in name or path.stat().st_size > 50 * MAX_FILE:
            continue
        data = path.read_bytes()
        if placed.get(name) == data:
            continue
        entry: dict[str, Any] = {"name": name, "state": "changed" if name in placed else "new", "size": len(data)}
        try:
            entry["text"] = _clip(data.decode("utf-8"), MAX_FILE)
        except UnicodeDecodeError:
            entry |= {"text": _clip(data.decode("cp1250", errors="replace"), MAX_FILE), "encoding": "cp1250"}
        out.append(entry)
    out += [{"name": name, "state": "deleted", "size": 0, "text": ""} for name in placed if name not in now]
    return out[:MAX_WRITTEN]


def run_files(
    files: Mapping[str, str | bytes],
    entry: str,
    timeout: float,
    stdin: str = "",
    args: Sequence[str] = (),
    env: Mapping[str, str] | None = None,
    max_output: int = MAX_OUTPUT,
    look: bool = False,
) -> RunResult:
    """Write ``files`` into an empty folder and run ``entry`` there. ``look`` also reports what the program wrote."""
    with tempfile.TemporaryDirectory(prefix="stacklab-run-") as tmp:
        root = Path(tmp).resolve()
        # the exact bytes: with Python's own newline handling the same file would differ between systems
        placed = {name: c if isinstance(c, bytes) else c.encode("utf-8") for name, c in files.items()}
        for name, content in placed.items():
            target = (root / name).resolve()
            if not target.is_relative_to(root):
                raise ValueError(f"file outside the run folder: {name}")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
        start = time.perf_counter()
        try:
            # The code is chapter content or the learner's own code: run it isolated.
            proc = subprocess.run(  # noqa: S603
                [sys.executable, "-I", "-X", "utf8", entry, *args],
                cwd=tmp,
                env={**child_env(), **(env or {})},
                input=stdin,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=timeout,
                check=False,
            )
        except subprocess.TimeoutExpired:
            return RunResult(None, "", "", time.perf_counter() - start)
        seconds = time.perf_counter() - start
        # „main.py”, as the chapters write it: the long name of the temporary folder would only confuse
        stderr = proc.stderr
        for folder in {str(root), tmp}:
            stderr = stderr.replace(f'File "{folder}{os.sep}', 'File "')
        written = _look(root, placed) if look else []
        return RunResult(proc.returncode, _clip(proc.stdout, max_output), _clip(stderr), seconds, written)


def run_code(code: str, timeout: float, stdin: str = "", data: Mapping[str, str | bytes] | None = None) -> RunResult:
    """Run ``code`` as main.py; ``data`` files (relative path -> text) are placed next to it."""
    return run_files({**(data or {}), "main.py": code}, "main.py", timeout, stdin, look=True)


DATA_SUFFIXES = {".json", ".jsonl", ".csv", ".txt", ".log"}


def chapter_data(chapter_dir: Path, spec: str | None) -> dict[str, str | bytes]:
    """Read the files an example names in ``data=`` (comma-separated, under the chapter's data/ folder)."""
    out: dict[str, str | bytes] = {}
    base = (chapter_dir / "data").resolve()
    for rel in filter(None, (s.strip() for s in (spec or "").split(","))):
        path = (chapter_dir / rel).resolve()
        if not path.is_relative_to(base) or path.suffix.lower() not in DATA_SUFFIXES or not path.is_file():
            raise ValueError(f"data file not allowed or missing: {rel}")
        out[rel] = path.read_bytes()
    return out
