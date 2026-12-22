# Runs inside the sandbox: imports the learner's solution.py, then runs every
# check_* function of checks.py and prints the results as JSON.
import contextlib
import importlib
import io
import json
import os
import sys
import traceback
from typing import Any

# python -I does not put the script's folder on sys.path; this folder is ours.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
result: dict[str, Any] = {"loaded": False, "load_error": None, "stdout": "", "checks": []}
checks = importlib.import_module("checks")
# A check file may give the program its keyboard input: STDIN = "500\n365\n".
sys.stdin = io.StringIO(getattr(checks, "STDIN", ""))
buffer = io.StringIO()
try:
    with contextlib.redirect_stdout(buffer):
        solution = importlib.import_module("solution")
    result["loaded"] = True
except BaseException as exc:
    tb = traceback.extract_tb(exc.__traceback__)
    line = next((f.lineno for f in reversed(tb) if f.filename.endswith("solution.py")), None)
    if isinstance(exc, SyntaxError):
        line = exc.lineno
    result["load_error"] = {"type": type(exc).__name__, "message": str(exc), "line": line}
result["stdout"] = buffer.getvalue()

if result["loaded"]:
    for name in [n for n in vars(checks) if n.startswith("check_")]:  # in file order
        fn = getattr(checks, name)
        title = (fn.__doc__ or name).strip().splitlines()[0]
        entry: dict[str, Any] = {"name": name, "title": title, "passed": False, "message": ""}
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                fn(solution, result["stdout"])
            entry["passed"] = True
        except AssertionError as exc:
            entry["message"] = str(exc)
        except BaseException as exc:
            entry["message"] = f"{type(exc).__name__}: {exc}"
        result["checks"].append(entry)
sys.stdout = sys.__stdout__
print(json.dumps(result, ensure_ascii=False))
