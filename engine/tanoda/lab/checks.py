"""Exercise checks: run the learner's code against a chapter's ``checks/<id>.py``.

A check file defines ``check_*(solution, stdout)`` functions. The first line of
each docstring is the title shown to the learner. A failing check raises
``AssertionError`` with an explanation that points to the cause without giving
the solution away.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from tanoda.lab import errors, sandbox

HARNESS = (Path(__file__).parent / "_harness.py").read_text(encoding="utf-8")


def run_checks(check_source: str, solution: str, timeout: float = 10.0) -> dict[str, Any]:
    files = {"harness.py": HARNESS, "checks.py": check_source, "solution.py": solution}
    run = sandbox.run_files(files, "harness.py", timeout)
    if run.timed_out:
        return {
            "loaded": False,
            "load_error": {"type": "Timeout", "message": f"a futás {timeout:g} másodperc után leállt", "line": None},
            "checks": [],
            "stdout": "",
            "passed": False,
            "explanation": errors.explain_type("Timeout"),
        }
    try:
        data: dict[str, Any] = json.loads(run.stdout.strip().splitlines()[-1])
    except (json.JSONDecodeError, IndexError):
        last = run.stderr.strip().splitlines()[-1] if run.stderr.strip() else "no result"
        return {"loaded": False, "load_error": {"type": "HarnessError", "message": last}, "checks": [], "passed": False}
    data["passed"] = bool(data["loaded"] and data["checks"] and all(c["passed"] for c in data["checks"]))
    if data.get("load_error"):
        data["explanation"] = errors.explain_type(str(data["load_error"].get("type")))
    return data
