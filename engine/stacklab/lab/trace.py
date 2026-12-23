"""Step-by-step execution: run code once under a tracer, return every step.

Stepping back is replaying the recorded steps, so it is exact and needs no
second run.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from stacklab.lab import errors, sandbox

# the recording is not the program's output: 500 steps with their variables are longer than what a program may print
MAX_RECORDING = 20_000_000
TRACER = (Path(__file__).parent / "_tracer.py").read_text(encoding="utf-8")


def trace(code: str, timeout: float = 5.0, stdin: str = "") -> dict[str, Any]:
    run = sandbox.run_files(
        {"tracer.py": TRACER, "learner.py": code}, "tracer.py", timeout, stdin, max_output=MAX_RECORDING
    )
    if run.timed_out:
        return {
            "steps": [],
            "stdout": "",
            "truncated": False,
            "error": {"type": "Timeout", "message": f"a futás {timeout:g} másodperc után leállt", "line": None},
            "explanation": errors.explain_type("Timeout"),
        }
    try:
        data: dict[str, Any] = json.loads(run.stdout)
    except json.JSONDecodeError:
        last = run.stderr.strip().splitlines()[-1] if run.stderr.strip() else "the tracer produced no result"
        data = {"steps": [], "stdout": "", "truncated": False, "error": {"type": "TracerError", "message": last}}
    if data.get("error"):
        data["explanation"] = errors.explain_type(str(data["error"].get("type")))
    return data
