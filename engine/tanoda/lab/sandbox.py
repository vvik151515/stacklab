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


def _clip(text: str) -> str:
    if len(text) <= MAX_OUTPUT:
        return text
    return text[:MAX_OUTPUT] + f"\n… (output cut at {MAX_OUTPUT} characters)"


def run_files(files: dict[str, str], entry: str, timeout: float, stdin: str = "") -> RunResult:
    """Write ``files`` into an empty folder and run ``entry`` there."""
    with tempfile.TemporaryDirectory(prefix="tanoda-run-") as tmp:
        for name, text in files.items():
            (Path(tmp) / name).write_text(text, encoding="utf-8")
        start = time.perf_counter()
        try:
            # The code is chapter content or the learner's own code: run it isolated.
            proc = subprocess.run(  # noqa: S603
                [sys.executable, "-I", "-X", "utf8", entry],
                cwd=tmp,
                env=child_env(),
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
        return RunResult(proc.returncode, _clip(proc.stdout), _clip(proc.stderr), time.perf_counter() - start)


def run_code(code: str, timeout: float, stdin: str = "") -> RunResult:
    return run_files({"main.py": code}, "main.py", timeout, stdin)
