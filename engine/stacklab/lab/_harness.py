# Runs inside the sandbox: imports the learner's solution.py, then runs every
# check_* function of checks.py and prints the results as JSON.
import ast
import contextlib
import importlib
import importlib.machinery
import io
import json
import os
import re
import sys
import tempfile
import traceback
import types
from typing import Any

# python -I does not put the script's folder on sys.path; this folder is ours.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
result: dict[str, Any] = {"loaded": False, "load_error": None, "stdout": "", "checks": []}
checks = importlib.import_module("checks")
# A check file may give the program its keyboard input: STDIN = "500\n365\n".
sys.stdin = io.StringIO(getattr(checks, "STDIN", ""))
buffer = io.StringIO()


def run_program(stdin: str = "", left: list[str] | None = None) -> str:
    """The learner's whole program once more, with other keyboard input. Returns what it prints.

    A program may stop itself with ``SystemExit``: its text goes to ``left``, and is a failure without it.
    """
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
    except SystemExit as exc:
        if left is None:
            raise AssertionError(f"a program itt nem érhetne véget, mégis leállt ezzel: {exc}") from None
        left.append("" if exc.code in (None, 0) else str(exc.code))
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
                    node.value = ast.parse(repr(new), mode="eval").body
            exec(compile(ast.Module([node], []), "solution.py", "exec"), env)  # noqa: S102
    if names:
        raise AssertionError(f"a program elején maradjon meg ez a változó, és abból számolj: {', '.join(names)}")
    if data:
        missing = ", ".join(str(k) for k in data)
        raise AssertionError(f"ezt a megadott adatot tedd egy saját változóba a program elején: {missing}")
    return env, out.getvalue()


def ends_with(given: dict[str, str | bytes], stdin: str = "") -> tuple[str, dict[str, str], str]:
    """Like ``with_files``, for a program that may stop itself: the third value is the text of its ``SystemExit``.

    It is empty if the program ran to its end. A program that prints the text and goes on has not stopped.
    """
    left: list[str] = []
    out, after = with_files(given, stdin, left)
    return out, after, "".join(left)


def with_files(
    given: dict[str, str | bytes], stdin: str = "", left: list[str] | None = None
) -> tuple[str, dict[str, str]]:
    """The learner's program in a folder of its own that holds exactly these files. Returns what it prints, and the
    folder afterwards.

    A text is written as it stands, so ``"a\\r\\n"`` keeps its line ending, and so does the text that comes back.
    """
    before = os.getcwd()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        for name, content in given.items():
            path = os.path.join(tmp, name)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as f:
                f.write(content if isinstance(content, bytes) else content.encode("utf-8"))
        os.chdir(tmp)
        try:
            out = run_program(stdin, left)
        finally:
            os.chdir(before)
        after = {}
        for folder, _, names in os.walk(tmp):
            for name in names:
                path = os.path.join(folder, name)
                shown = os.path.relpath(path, tmp).replace(os.sep, "/")
                with open(path, "rb") as f:
                    data = f.read()
                try:
                    after[shown] = data.decode("utf-8")
                except UnicodeDecodeError:
                    if data != given.get(shown):  # a file the program left alone may be in any encoding
                        raise AssertionError(f"{shown}: nem UTF-8 kódolással írtad ki") from None
    return out, after


def typed_in(value: float) -> bool:
    """Did the learner write this number into the program, as a number or inside a text?

    Comments do not count: noting down the expected result is a good habit. ``1_50`` is the number 150.
    """
    folder = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(folder, "solution.py"), encoding="utf-8") as f:
        constants = [n.value for n in ast.walk(ast.parse(f.read())) if isinstance(n, ast.Constant)]
    return any(
        re.search(rf"(?<!\d){re.escape(str(value))}(?!\d)", c) is not None if isinstance(c, str) else c == value
        for c in constants
        if isinstance(c, str | int | float) and not isinstance(c, bool)
    )


# A number as a reader sees it: with its sign, and not the 01 of web01. A hyphen between two values is no sign.
NUMBER = re.compile(r"(?<![\w.,])[-\u2212]?\d+(?:[.,]\d+)?")


def numbers(text: str) -> list[str]:
    """The numbers of a printed text, with their signs; 73,0 is read as 73.0."""
    return [m.group().replace(",", ".").replace("\u2212", "-") for m in NUMBER.finditer(text)]


def rounds_to(shown: str, exact: float) -> bool:
    """Is it the exact value, rounded to as many places as it shows? 33 and 33.3 are 100/3, 33.0 is not."""
    places = len(shown.partition(".")[2])
    return bool(abs(float(shown) - exact) <= 0.5 / 10**places + 1e-9)


def _label(earlier: str, line_start: str, after: str, words: tuple[str, ...]) -> str | None:
    """Which of the words does a number belong to: the nearest one before it, or the one after it in a line
    that starts with a number, such as "73.0 % disk, 70.0 % memory"."""
    if not any(w in line_start for w in words) and any(w in after for w in words):
        return min((w for w in words if w in after), key=after.find)
    return max((w for w in words if w in earlier), key=earlier.rfind, default=None)


def shows(
    text: str,
    value: str,
    what: str,
    units: tuple[str, ...] = (),
    about: tuple[str, ...] = (),
    other: tuple[str, ...] = (),
) -> None:
    """The report shows ``value`` for ``what``: with the right sign, one of the ``units``, and under the right label.

    The learner decides what the report looks like, so the place is free. The unit may stand on either side of the
    number, up to the neighbouring numbers of the line. ``about`` holds the lowercase words that name the quantity,
    ``other`` the words of the quantities it could be mixed up with.
    """
    seen: list[str] = []
    problem = ""
    earlier = ""
    for line in text.lower().split("\n"):
        found = list(NUMBER.finditer(line))
        for k, m in enumerate(found):
            got = numbers(m.group())[0]
            seen.append(got)
            if got != value and not (value.isdecimal() and got == value.zfill(2)):
                continue
            before = line[found[k - 1].end() if k else 0 : m.start()]
            after = line[m.end() : found[k + 1].start() if k + 1 < len(found) else len(line)]
            if units and not any(u.lower() in part for u in units for part in (before, after)):
                problem = f"{what} {value}, ez jó; de hiányzik mellőle a mértékegysége ({units[0]})"
                continue
            if (
                about
                and _label(earlier + line[: m.start()], line[: found[0].start()], after, (*about, *other)) not in about
            ):
                problem = f"a {value} megjelenik, de nem derül ki, hogy ez {what}: írd elé, mire vonatkozik"
                continue
            return
        earlier += line + "\n"
    if not problem:
        sign = " Az előjele rossz." if f"-{value}" in seen else ""
        problem = f"{what} {value} kellene, de a kiírt számok ezek: {', '.join(seen) or 'egy sincs'}.{sign}"
    raise AssertionError(problem)


def predicted(name: str, want: Any, why: str) -> None:
    """The learner wrote what they expect into a variable, before running anything. ``why`` leads back to the rule
    and does not give the answer away."""
    got = getattr(sys.modules["solution"], name, "?")
    if got == "?" or got is ...:
        raise AssertionError(f"ide még nem írtál választ: {name}")
    if isinstance(got, str) and isinstance(want, str):
        right = " ".join(got.split()) == " ".join(want.split())
    elif isinstance(got, str) and got.strip() == str(want):
        raise AssertionError(f"{name}: jó irány, de idézőjel nélkül írd; így szöveg, nem {type(want).__name__}")
    else:
        right = got == want and isinstance(got, bool) == isinstance(want, bool)
    if not right:
        raise AssertionError(f"{name}: {why}")


def decides(out: str, want: str, options: tuple[str, ...], given: str) -> None:
    """The program picks exactly this one of its possible messages. Case, spaces and the final full stop are free."""

    def plain(text: str) -> str:
        return " ".join(text.lower().split()).rstrip(".")

    printed = plain(out)
    said = [o for o in options if plain(o) in printed]
    said = [o for o in said if not any(plain(o) in plain(p) and o != p for p in said)]
    if said == [want]:
        return
    if want in said:
        raise AssertionError(f"{given}: egyszerre több válasz is megjelenik: {', '.join(said)}")
    raise AssertionError(f"{given}: ezt vártam: {want!r}, de ez jött: {said[0] if said else out.strip()!r}")


for helper in (run_program, run_with, with_files, ends_with, typed_in, numbers, rounds_to, shows, predicted, decides):
    vars(checks)[helper.__name__] = helper
# Not a plain import: a program that stops itself on its given files is a solution too, and an import would drop it.
loader = importlib.machinery.SourceFileLoader("solution", os.path.join(os.path.dirname(__file__), "solution.py"))
solution = types.ModuleType(loader.name)
solution.__file__ = loader.path
sys.modules["solution"] = solution
try:
    with contextlib.redirect_stdout(buffer), contextlib.suppress(SystemExit):
        loader.exec_module(solution)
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
                note = fn(solution, result["stdout"])
            entry.update(passed=True, message=note if isinstance(note, str) else "")
        except AssertionError as exc:
            entry["message"] = str(exc)
        except BaseException as exc:
            entry["message"] = f"{type(exc).__name__}: {exc}"
            if isinstance(exc, AttributeError) and exc.obj is solution:
                entry["message"] = f"nincs ilyen nevű változó vagy függvény a programban: {exc.name}"
        result["checks"].append(entry)
sys.stdout = sys.__stdout__
print(json.dumps(result, ensure_ascii=False))
