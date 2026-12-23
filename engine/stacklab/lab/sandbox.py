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
from dataclasses import dataclass
from pathlib import Path

MAX_OUTPUT = 64_000


@dataclass
class RunResult:
    exit_code: int | None  # None: stopped by the timeout
    stdout: str
    stderr: str
    seconds: float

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


def run_files(
    files: dict[str, str],
    entry: str,
    timeout: float,
    stdin: str = "",
    args: Sequence[str] = (),
    env: Mapping[str, str] | None = None,
    max_output: int = MAX_OUTPUT,
) -> RunResult:
    """Write ``files`` into an empty folder and run ``entry`` there."""
    with tempfile.TemporaryDirectory(prefix="stacklab-run-") as tmp:
        root = Path(tmp).resolve()
        for name, text in files.items():
            target = (root / name).resolve()
            if not target.is_relative_to(root):
                raise ValueError(f"file outside the run folder: {name}")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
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
        return RunResult(
            proc.returncode, _clip(proc.stdout, max_output), _clip(proc.stderr), time.perf_counter() - start
        )


def run_code(code: str, timeout: float, stdin: str = "", data: dict[str, str] | None = None) -> RunResult:
    """Run ``code`` as main.py; ``data`` files (relative path -> text) are placed next to it."""
    return run_files({**(data or {}), "main.py": code}, "main.py", timeout, stdin)


DATA_SUFFIXES = {".json", ".jsonl", ".csv", ".txt", ".log"}


def chapter_data(chapter_dir: Path, spec: str | None) -> dict[str, str]:
    """Read the files an example names in ``data=`` (comma-separated, under the chapter's data/ folder)."""
    out: dict[str, str] = {}
    base = (chapter_dir / "data").resolve()
    for rel in filter(None, (s.strip() for s in (spec or "").split(","))):
        path = (chapter_dir / rel).resolve()
        if not path.is_relative_to(base) or path.suffix.lower() not in DATA_SUFFIXES or not path.is_file():
            raise ValueError(f"data file not allowed or missing: {rel}")
        out[rel] = path.read_text(encoding="utf-8")
    return out
