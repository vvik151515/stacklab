# Runs inside the sandbox, in one of three modes (job.json):
#   make: load situation.py, draw the variant of a seed, and run its programs on its cases;
#   run:  run the learner's program on the cases of a variant;
#   each: run several programs on one case.
# Prints one JSON document.
import ast
import builtins
import contextlib
import io
import json
import os
import random
import runpy
import string
import tempfile
import traceback
from pathlib import Path
from typing import Any

MAX_OUT = 20_000
HERE = os.path.dirname(os.path.abspath(__file__))


class Output(io.StringIO):
    def write(self, s: str) -> int:
        if self.tell() + len(s) > MAX_OUT:
            raise RuntimeError("túl sok kimenet: lehet, hogy egy ciklus nem áll le")
        return super().write(s)


def with_values(source: str, values: dict[str, Any]) -> ast.Module:
    """The program with other starting values: the first top-level assignment of each name is replaced."""
    tree = ast.parse(source, "main.py")
    for name, value in values.items():
        for node in tree.body:
            if (
                isinstance(node, ast.Assign)
                and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name)
                and node.targets[0].id == name
            ):
                node.value = ast.copy_location(ast.parse(repr(value), mode="eval").body, node.value)
                break
        else:
            raise LookupError(f"a program elején nem találom a megadott {name} változót")
    return ast.fix_missing_locations(tree)


def run_program(source: str, case: dict[str, Any]) -> dict[str, Any]:
    """One case, in a folder of its own that holds only the files of the case (``files``, name -> text)."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        given = {}
        for name, text in case.get("files", {}).items():
            path = Path(tmp) / name
            path.parent.mkdir(parents=True, exist_ok=True)
            given[name] = text.encode(case.get("encodings", {}).get(name, "utf-8"))
            path.write_bytes(given[name])
        os.chdir(tmp)
        try:
            result = in_folder(source, case)
        finally:
            os.chdir(HERE)
        now = {p.relative_to(tmp).as_posix(): p.read_bytes() for p in Path(tmp).rglob("*") if p.is_file()}
    # only what the program changed: a new text, or None for a file it deleted
    changed = {name: data.decode("utf-8", "replace") for name, data in sorted(now.items()) if given.get(name) != data}
    changed |= {name: None for name in given if name not in now}
    return result | ({"files": changed} if changed else {})


def call(case: dict[str, Any], names: dict[str, Any]) -> str:
    """What the called function gives. In a case with ``raises`` the exception of that name is the right answer."""
    try:
        return repr(eval(case["call"], names))  # noqa: S307 - the case comes from the content pack
    except Exception as exc:
        if case.get("raises") in [c.__name__ for c in type(exc).__mro__]:
            return f"{case['raises']} kivétel"
        raise


def in_folder(source: str, case: dict[str, Any]) -> dict[str, Any]:
    lines = iter(str(case.get("stdin", "")).splitlines())

    def read(prompt: object = "") -> str:  # the prompt is not part of the compared output
        try:
            return next(lines)
        except StopIteration:
            raise EOFError("a program több sort kért be, mint amennyit a feladat megad") from None

    out = Output()
    error: dict[str, Any] | None = None
    value: str | None = None
    stop: str | None = None
    try:
        code = compile(with_values(source, case.get("values", {})), "main.py", "exec")
        names: dict[str, Any] = {"__name__": "__main__", "input": read}
        with contextlib.redirect_stdout(out):
            exec(code, names)  # noqa: S102 - the sandbox exists to run this program
            if "call" in case:
                value = call(case, names)
    except SystemExit as exc:  # the program decided to stop: a result, not a mistake
        stop = "" if exc.code in (None, 0) else str(exc.code)
    except BaseException as exc:
        line = next(
            (f.lineno for f in reversed(traceback.extract_tb(exc.__traceback__)) if f.filename == "main.py"), None
        )
        if isinstance(exc, SyntaxError):
            line = exc.lineno
        error = {"type": type(exc).__name__, "message": str(exc), "line": line}
    return {"out": out.getvalue(), "value": value, "error": error} | ({"stop": stop} if stop else {})


def make(seed: int) -> dict[str, Any]:
    ns = runpy.run_path(os.path.join(HERE, "situation.py"))
    rng = random.Random(seed)  # noqa: S311 - a repeatable draw, not a secret
    values = ns["make"](rng)
    cases = ns["cases"](rng, values)

    def fill(text: str) -> str:
        return string.Template(text.strip("\n")).substitute(values)

    solution = fill(ns["SOLUTION"])
    return {
        "chapter": ns["CHAPTER"],
        "objectives": ns["OBJECTIVES"].split(),
        "title": ns["TITLE"],
        "kind": ns.get("KIND", "program"),
        "described": ns.get("DESCRIBED", "").split(),
        "task": fill(ns["TASK"]),
        "starter": fill(ns.get("STARTER", "")),
        "solution": solution,
        "why": fill(ns["WHY"]),
        "help": [fill(h) for h in ns.get("HELP", [])],
        "cases": [{**c, "expected": run_program(solution, c)} for c in cases],
        "mistakes": [
            {"why": fill(why), "program": fill(program), "outputs": [run_program(fill(program), c) for c in cases]}
            for why, program in ns["MISTAKES"]
        ],
    }


with open(os.path.join(HERE, "job.json"), encoding="utf-8") as f:
    job = json.load(f)
if job["mode"] == "make":
    result: Any = make(job["seed"])
elif job["mode"] == "each":
    result = [run_program(program, job["case"]) for program in job["programs"]]
else:
    result = [run_program(job["program"], c) for c in job["cases"]]
builtins.print(json.dumps(result, ensure_ascii=False))
