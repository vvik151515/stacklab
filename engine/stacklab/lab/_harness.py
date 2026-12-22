# Runs inside the sandbox: imports the learner's solution.py, then runs every
# check_* function of checks.py and prints the results as JSON.
import ast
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


def run_program(stdin: str = "") -> str:
    """The learner's whole program once more, with other keyboard input. Returns what it prints."""
    folder = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(folder, "solution.py"), encoding="utf-8") as f:
        code = compile(f.read(), "solution.py", "exec")
    old, out = sys.stdin, io.StringIO()
    sys.stdin = io.StringIO(stdin)
    try:
        with contextlib.redirect_stdout(out):
            exec(code, {"__name__": "__main__"})  # noqa: S102 - running the learner's code is the point
    except EOFError:
        raise AssertionError(
            "a program több bemenetet kért, mint amennyi a leírás szerint kell. Bemenet: "
            + ", ".join(stdin.split("\n")[:-1])
        ) from None
    finally:
        sys.stdin = old
    return out.getvalue()


def run_with(names: dict[str, Any] | None = None, data: dict[Any, Any] | None = None) -> tuple[dict[str, Any], str]:
    """The learner's program with other starting data. Returns its variables and what it prints.

    ``names`` gives new values by variable name. ``data`` gives them by the old
    value, whatever the variable is called. The whole right side is replaced, so
    200000, 200_000 and 2 * 10 ** 5 are all the same starting value.
    """
    folder = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(folder, "solution.py"), encoding="utf-8") as f:
        tree = ast.parse(f.read(), "solution.py")
    names, data = dict(names or {}), dict(data or {})
    env: dict[str, Any] = {"__name__": "__main__"}
    with contextlib.redirect_stdout(io.StringIO()) as out:
        for node in tree.body:
            if isinstance(node, ast.Assign):
                target = node.targets[0]
                name = target.id if len(node.targets) == 1 and isinstance(target, ast.Name) else None
                new = names.pop(name) if name in names else None
                if new is None and data:
                    value = eval(compile(ast.Expression(node.value), "solution.py", "eval"), env)  # noqa: S307
                    new = data.pop(value) if isinstance(value, int | float) and value in data else None
                if new is not None:
                    node.value = ast.copy_location(ast.Constant(new), node.value)
            exec(compile(ast.Module([node], []), "solution.py", "exec"), env)  # noqa: S102
    if names:
        raise AssertionError(f"a program elején maradjon meg ez a változó, és abból számolj: {', '.join(names)}")
    if data:
        missing = ", ".join(str(k) for k in data)
        raise AssertionError(f"ezt a megadott adatot tedd egy saját változóba a program elején: {missing}")
    return env, out.getvalue()


vars(checks)["run_program"] = run_program
vars(checks)["run_with"] = run_with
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
