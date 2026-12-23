"""Exercise checks: run the learner's code against a chapter's ``checks/<id>.py``.

A check file defines ``check_*(solution, stdout)`` functions. The first line of
each docstring is the title shown to the learner. A failing check raises
``AssertionError`` with an explanation that points to the cause without giving
the solution away.
"""

from __future__ import annotations

import ast
import json
from collections.abc import Mapping
from pathlib import Path
from typing import Any

from stacklab.lab import errors, sandbox

HARNESS = (Path(__file__).parent / "_harness.py").read_text(encoding="utf-8")


def is_sample(file: Path) -> bool:
    """A sample solution next to the check file, not a check itself: known wrong, right but written another way,
    or the reference for an exercise in a folder."""
    return "_wrong_" in file.stem or "_ok_" in file.stem or file.stem.endswith("_ref")


def stdin_of(check_source: str) -> str:
    """The keyboard input a check file gives the program (``STDIN = "..."``), read without running the file."""
    for node in ast.parse(check_source).body:
        if (
            isinstance(node, ast.Assign)
            and [t.id for t in node.targets if isinstance(t, ast.Name)] == ["STDIN"]
            and isinstance(node.value, ast.Constant)
            and isinstance(node.value.value, str)
        ):
            return node.value.value
    return ""


def run_checks(
    check_source: str, solution: str, timeout: float = 10.0, data: Mapping[str, str | bytes] | None = None
) -> dict[str, Any]:
    files = {**(data or {}), "harness.py": HARNESS, "checks.py": check_source, "solution.py": solution}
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
        result: dict[str, Any] = json.loads(run.stdout.strip().splitlines()[-1])
    except (json.JSONDecodeError, IndexError):
        last = run.stderr.strip().splitlines()[-1] if run.stderr.strip() else "no result"
        return {"loaded": False, "load_error": {"type": "HarnessError", "message": last}, "checks": [], "passed": False}
    result["passed"] = bool(result["loaded"] and result["checks"] and all(c["passed"] for c in result["checks"]))
    if result.get("load_error"):
        result["explanation"] = errors.explain_type(
            str(result["load_error"].get("type")), str(result["load_error"].get("message") or "")
        )
    return result
