# Runs inside the sandbox: executes learner.py under sys.settrace and prints
# one JSON document with every step. Kept free of stacklab imports on purpose.
import ast
import io
import json
import keyword
import re
import sys
import types
from collections.abc import Iterator
from itertools import islice
from typing import Any

MAX_STEPS = 500
MAX_REPR = 120
MAX_INLINE = 40  # a longer value is not written into the expression, the source text stays
MAX_CALC = 60  # recorded parts of one line
MAX_CELLS = 12  # drawn elements of one object
MAX_OBJECTS = 12  # drawn objects of one step
MAX_CELL = 36  # characters of a value written into the picture
BOXES = (list, tuple, dict, set, frozenset)  # what an arrow points to
FILE = "learner.py"
OPERATIONS = (ast.Call, ast.BinOp, ast.UnaryOp, ast.BoolOp, ast.Compare, ast.IfExp, ast.Subscript, ast.JoinedStr)
AUGMENTED = {ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.Div: "/", ast.FloorDiv: "//", ast.Mod: "%", ast.Pow: "**"}


class StepLimit(BaseException):
    pass


def show(value: object) -> dict[str, Any]:
    if isinstance(value, types.FunctionType):
        return {"type": "function", "repr": f"<függvény {value.__name__}>"}
    if isinstance(value, type):
        return {"type": "class", "repr": f"<osztály {value.__name__}>"}
    try:
        text = repr(value)
    except Exception as exc:  # a broken __repr__ must not stop the trace
        text = f"<repr hiba: {type(exc).__name__}>"
    if len(text) > MAX_REPR:
        text = text[: MAX_REPR - 1] + "…"
    return {"type": type(value).__name__, "repr": text}


def visible(name: str, value: object) -> bool:
    return not (name.startswith(("__", ".")) or isinstance(value, types.ModuleType))


def mark_shared(values: list[tuple[str, object]], shown: list[dict[str, Any]]) -> None:
    """Two names of one changeable object: a change through one shows through the other as well."""
    for (name, value), out in zip(values, shown, strict=True):
        if isinstance(value, (list, dict, set, bytearray)):
            same = sorted({n for n, v in values if v is value and n != name})
            if same:
                out["same"] = same


def fixed(value: Any) -> bool:
    """A short tuple of numbers and texts: nothing in it can change, so it is written out like a number."""
    if type(value) is not tuple or len(value) > MAX_CELLS:
        return False
    return all(not issubclass(type(v), BOXES) or fixed(v) for v in value)


def picture(frames: list[tuple[str, list[tuple[str, object]]]]) -> dict[str, Any] | None:
    """Names, objects and the arrows between them; None if there is nothing an arrow could point to.

    Numbers, texts and tuples of them cannot change, so sharing one has no visible effect: they are written out.
    The methods of the built-in type are called: a class of the learner must not notice that it is being drawn.
    """
    objects: list[dict[str, Any]] = []
    places: dict[int, int] = {}
    left_out = False

    def cell(value: object) -> dict[str, Any]:
        nonlocal left_out
        if issubclass(type(value), BOXES) and not fixed(value):
            if id(value) in places:
                return {"to": places[id(value)]}
            if len(places) < MAX_OBJECTS:
                return {"to": add(value)}
            left_out = True
        text = show(value)["repr"]
        return {"text": text if len(text) <= MAX_CELL else text[: MAX_CELL - 1] + "…"}

    def add(value: Any) -> int:
        at = places[id(value)] = len(objects)
        base: Any = next(b for b in BOXES if issubclass(type(value), b))
        drawn: dict[str, Any] = {"type": type(value).__name__, "kind": base.__name__, "size": base.__len__(value)}
        objects.append(drawn)
        first = list(islice(base.items(value) if base is dict else base.__iter__(value), MAX_CELLS))
        if base is dict:
            drawn["cells"] = [[show(k)["repr"], cell(v)] for k, v in first]
        else:
            drawn["cells"] = [[None if base in (set, frozenset) else str(i), cell(v)] for i, v in enumerate(first)]
        return at

    drawn_frames = [{"name": name, "names": [[k, cell(v)] for k, v in values]} for name, values in frames]
    return {"frames": drawn_frames, "objects": objects, "left_out": left_out} if objects else None


class Watcher:
    """Reports the value of every part of an expression while the program runs (ADR 0032).

    Each part is wrapped in a call that hands its value on unchanged, so the order of the evaluation and the parts
    that are left out are the real ones. The inside of a lambda or a comprehension is not split: it runs many times.
    """

    def __init__(self, source: str) -> None:
        self.source = source
        self.starts = [0]
        for line in source.splitlines(keepends=True):
            self.starts.append(self.starts[-1] + len(line))
        self.lines = source.splitlines()
        self.parts: list[ast.expr] = []
        self.quiet: set[int] = set()  # values as written: no calculation to show
        self.parents: dict[int, int] = {}
        self.heads: dict[int, ast.stmt] = {}  # line -> the statement whose own lines it is on
        self.short: set[int] = set()  # lines with a whole loop on them
        self.roots: dict[int, int] = {}  # line of a statement -> the part that is its whole expression

    def at(self, line: int, col: int) -> int:
        """Python counts columns in bytes; the source is text."""
        return self.starts[line - 1] + len(self.lines[line - 1].encode()[:col].decode())

    def span(self, node: ast.expr) -> tuple[int, int]:
        return self.at(node.lineno, node.col_offset), self.at(node.end_lineno or 0, node.end_col_offset or 0)

    def wrap(self, node: Any, parent: int = -1, quiet: bool = False) -> Any:
        if isinstance(node, ast.keyword | ast.Starred | ast.FormattedValue | ast.NamedExpr):
            node.value = self.wrap(node.value, parent)
            return node
        named = isinstance(node, ast.Name | ast.Attribute) and isinstance(node.ctx, ast.Load)
        literal = isinstance(node, ast.Constant) or (
            isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub) and isinstance(node.operand, ast.Constant)
        )
        k = parent
        watched = named or (quiet if literal else isinstance(node, OPERATIONS))
        if watched:
            k = len(self.parts)
            self.parts.append(node)
            self.parents[k] = parent
            if literal:
                self.quiet.add(k)
        if not literal and not named:
            self.inside(node, k)
        if not watched:
            return node
        call = ast.Call(ast.Name("__watch", ast.Load()), [ast.Constant(k), node], [])
        for new in (call, call.func, call.args[0]):
            ast.copy_location(new, node)
        return call

    def inside(self, node: Any, k: int) -> None:
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Attribute):
                node.func.value = self.wrap(node.func.value, k)
            node.args = [self.wrap(a, k) for a in node.args]
            node.keywords = [self.wrap(a, k) for a in node.keywords]
        elif isinstance(node, ast.BinOp):
            node.left, node.right = self.wrap(node.left, k), self.wrap(node.right, k)
        elif isinstance(node, ast.UnaryOp):
            node.operand = self.wrap(node.operand, k)
        elif isinstance(node, ast.BoolOp):
            node.values = [self.wrap(v, k, quiet=True) for v in node.values]
        elif isinstance(node, ast.Compare):
            node.left, node.comparators = self.wrap(node.left, k), [self.wrap(c, k) for c in node.comparators]
        elif isinstance(node, ast.IfExp):
            node.test = self.wrap(node.test, k)
            node.body, node.orelse = self.wrap(node.body, k, quiet=True), self.wrap(node.orelse, k, quiet=True)
        elif isinstance(node, ast.Subscript):
            node.value, node.slice = self.wrap(node.value, k), self.wrap(node.slice, k)
        elif isinstance(node, ast.Slice):
            for name in ("lower", "upper", "step"):
                if getattr(node, name) is not None:
                    setattr(node, name, self.wrap(getattr(node, name), k))
        elif isinstance(node, ast.JoinedStr):
            node.values = [self.wrap(v, k) if isinstance(v, ast.FormattedValue) else v for v in node.values]
        elif isinstance(node, ast.List | ast.Tuple | ast.Set):
            node.elts = [self.wrap(e, k) for e in node.elts]
        elif isinstance(node, ast.Dict):
            node.keys = [self.wrap(e, k) if e is not None else None for e in node.keys]
            node.values = [self.wrap(e, k) for e in node.values]

    def program(self) -> ast.Module:
        tree = ast.parse(self.source, FILE)
        for stmt in [n for n in ast.walk(tree) if isinstance(n, ast.stmt)]:
            body = getattr(stmt, "body", None)
            field = {ast.If: "test", ast.While: "test", ast.For: "iter", ast.Assert: "test"}.get(type(stmt), "value")
            expr = getattr(stmt, field, None)
            end = (expr.end_lineno if expr is not None else stmt.lineno) if body else stmt.end_lineno
            if isinstance(stmt, ast.For | ast.While) and stmt.body[0].lineno == stmt.lineno:
                self.short.add(stmt.lineno)
            for line in range(stmt.lineno, (end or stmt.lineno) + 1):
                self.heads[line] = stmt
            if isinstance(expr, ast.expr) and not (isinstance(stmt, ast.Expr) and isinstance(expr, ast.Constant)):
                first = len(self.parts)
                setattr(stmt, field, self.wrap(expr, quiet=isinstance(stmt, ast.If | ast.While | ast.AugAssign)))
                if len(self.parts) > first:
                    self.roots[stmt.lineno] = first
        return tree

    # --- what the recorded values say about one run of a line ---------------------------

    def _text(self, start: int, end: int, done: list[tuple[int, int, str]]) -> str:
        """The source from ``start`` to ``end``, with the parts that are done written as their values."""
        out, at = [], start
        for a, b, text in sorted(d for d in done if start <= d[0] and d[1] <= end):
            after = self.source[b:end].lstrip()
            loose = (text.startswith("-") and after.startswith("**")) or (text[-1:].isdigit() and after.startswith("."))
            out += [self.source[at:a], f"({text})" if loose else text]
            at = b
        return " ".join("".join([*out, self.source[at:end]]).split())

    def _widen(self, start: int, end: int) -> tuple[int, int]:
        """With the brackets around it, if they only group: (500 - 365) becomes 135, not (135)."""
        while True:
            before, after = self.source[:start].rstrip(), self.source[end:]
            tail = after.lstrip()
            if not before.endswith("(") or not tail.startswith(")"):
                return start, end
            word = re.search(r"[\w)\]\"']+$", before[:-1].rstrip())
            if word and not keyword.iskeyword(word[0]):
                return start, end  # the brackets of a call
            start, end = len(before) - 1, end + len(after) - len(tail) + 1

    def _below(self, k: int) -> Iterator[int]:
        return (j for j, p in self.parents.items() if p == k)

    def _touched(self, k: int, seen: set[int]) -> bool:
        return k in seen or any(self._touched(j, seen) for j in self._below(k))

    def rows(self, calc: list[tuple[int, dict[str, Any]]], line: int, failed: bool) -> list[dict[str, Any]]:
        """One row per operation, in the order they happened, then what was left out and why."""
        done: list[tuple[int, int, str]] = []
        out: list[dict[str, Any]] = []
        for k, value in calc:
            node = self.parts[k]
            start, end = self.span(node)
            text = self._text(start, end, done)
            simple = k in self.quiet or isinstance(node, ast.Name | ast.Attribute)
            inline = len(value["repr"]) <= MAX_INLINE and not value["repr"].startswith("<")
            if not simple and text != value["repr"]:
                prints = isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "print"
                out.append({"expr": text, "value": None if prints else value["repr"]})
            wide = (start, end) if simple else self._widen(start, end)
            done = [d for d in done if not (wide[0] <= d[0] and d[1] <= wide[1])]
            done.append((*wide, value["repr"] if inline and k not in self.quiet and not self._same(k, value) else text))
        seen = {k for k, _ in calc}
        root = self.roots.get(line)
        if root is None:
            return out
        for k in [j for j in range(root, len(self.parts)) if self._under(j, root)]:
            node = self.parts[k]
            if k in seen and isinstance(node, ast.BoolOp | ast.IfExp):
                why = "if" if isinstance(node, ast.IfExp) else "and" if isinstance(node.op, ast.And) else "or"
                out += [
                    {"skipped": self._text(*self.span(self.parts[j]), []), "why": why}
                    for j in self._below(k)
                    if not self._touched(j, seen)
                ]
        if failed:
            stuck = [k for k in range(root, len(self.parts)) if self._under(k, root) and k not in seen]
            stuck = [k for k in stuck if k not in self.quiet and all(j in seen for j in self._below(k))]
            if stuck:
                out.append({"expr": self._text(*self.span(self.parts[stuck[0]]), done), "failed": True})
        return out

    def _same(self, k: int, value: dict[str, Any]) -> bool:
        """``a is b`` asks about the object. Two lists written out look equal, so the names stay."""
        above = self.parts[self.parents[k]] if self.parents[k] != -1 else None
        asks = isinstance(above, ast.Compare) and any(isinstance(op, ast.Is | ast.IsNot) for op in above.ops)
        return asks and value["type"] in [b.__name__ for b in BOXES]

    def _under(self, k: int, root: int) -> bool:
        while k != -1 and k != root:
            k = self.parents[k]
        return k == root

    def about(self, step: dict[str, Any]) -> None:
        """Turns the recorded values of a step into what the page shows."""
        calc, line = step.pop("calc"), step["line"]
        stmt = self.heads.get(line)
        if stmt is None:
            return
        step["kind"] = type(stmt).__name__.lower()
        rows = self.rows(calc, stmt.lineno, bool(step.pop("failed", False)))
        if rows:
            step["rows"] = rows
        if isinstance(stmt, ast.If | ast.While):
            root = self.roots.get(stmt.lineno)
            tested = [v["repr"] for k, v in calc if k == root]
            constant = stmt.test.value if isinstance(stmt.test, ast.Constant) else None
            if tested or constant is not None:
                truth = step.pop("truth", None)
                step["test"] = bool(constant) if truth is None else truth
                body, other = stmt.body, stmt.orelse
                if not step["test"] and body[0].lineno > stmt.lineno:
                    step["skip"] = [body[0].lineno, body[-1].end_lineno]
                elif step["test"] and other and isinstance(stmt, ast.If):
                    step["skip"] = [(body[-1].end_lineno or 0) + 1, other[-1].end_lineno]
        step.pop("truth", None)
        if isinstance(stmt, ast.For):
            step["body"] = [stmt.body[0].lineno, stmt.body[-1].end_lineno]
        if isinstance(stmt, ast.AugAssign) and isinstance(stmt.target, ast.Name) and type(stmt.op) in AUGMENTED:
            step["grows"] = [stmt.target.id, AUGMENTED[type(stmt.op)], self._grown(stmt, calc)]

    def _grown(self, stmt: ast.AugAssign, calc: list[tuple[int, dict[str, Any]]]) -> str:
        root = self.roots.get(stmt.lineno)
        last = [v["repr"] for k, v in calc if k == root]
        return last[0] if last and len(last[0]) <= MAX_INLINE else ""


def main() -> None:
    with open(FILE, encoding="utf-8") as f:
        source = f.read()
    out = io.StringIO()
    steps: list[dict[str, Any]] = []
    result: dict[str, Any] = {"steps": steps, "stdout": "", "error": None, "truncated": False}
    watcher = Watcher(source)
    running: dict[int, dict[str, Any]] = {}  # frame -> its step that runs now
    frames: dict[int, int] = {}  # frame -> its number; a frame that ended gives its number up
    pictures: dict[str, int] = {}  # drawn memory -> its number

    def watch(k: int, value: Any) -> Any:
        step = running.get(id(sys._getframe(1)))
        if step is not None and len(step["calc"]) < MAX_CALC:
            step["calc"].append((k, show(value)))
            if k == watcher.roots.get(step["head"]) and step["test_line"]:
                step["truth"] = bool(value)
        return value

    def stack_of(frame: types.FrameType | None) -> list[str]:
        names: list[str] = []
        while frame is not None:
            if frame.f_code.co_filename == FILE:
                names.append("<modul>" if frame.f_code.co_name == "<module>" else frame.f_code.co_name)
            frame = frame.f_back
        return list(reversed(names))

    def memory_of(frame: types.FrameType | None) -> int | None:
        """The picture is the same for many steps, so every one of them is stored once."""
        chain: list[tuple[str, list[tuple[str, object]]]] = []
        while frame is not None:
            if frame.f_code.co_filename == FILE:
                name = "<modul>" if frame.f_code.co_name == "<module>" else frame.f_code.co_name
                values = [(k, v) for k, v in frame.f_locals.items() if visible(k, v)]
                chain.append((name, [(k, v) for k, v in values if not isinstance(v, (types.FunctionType, type))]))
            frame = frame.f_back
        drawn = picture(chain[::-1])
        return None if drawn is None else pictures.setdefault(json.dumps(drawn, ensure_ascii=False), len(pictures))

    def record(frame: types.FrameType, event: str, extra: dict[str, Any] | None = None) -> None:
        if len(steps) >= MAX_STEPS:
            result["truncated"] = True
            raise StepLimit
        own = [(k, v) for k, v in frame.f_locals.items() if visible(k, v)]
        outer = (
            [(k, v) for k, v in frame.f_globals.items() if visible(k, v)]
            if frame.f_locals is not frame.f_globals
            else []
        )
        shown = [show(v) for _, v in own + outer]
        mark_shared(own + outer, shown)
        step: dict[str, Any] = {
            "line": frame.f_lineno,
            "event": event,
            "frame": frames.setdefault(id(frame), len(frames) + len(steps)),
            "calc": [],
            "function": stack_of(frame)[-1],
            "stack": stack_of(frame),
            "locals": {k: s for (k, _), s in zip(own, shown, strict=False)},
            "stdout_len": len(out.getvalue()),
            "memory": memory_of(frame),
        }
        if frame.f_code.co_name != "<module>":
            step["globals"] = {k: s for (k, _), s in zip(outer, shown[len(own) :], strict=True)}
        if extra:
            step.update(extra)
        head = watcher.heads.get(frame.f_lineno)
        step["head"] = head.lineno if head else 0
        step["test_line"] = isinstance(head, ast.If | ast.While)
        if event == "exception" and id(frame) in running:
            running[id(frame)]["failed"] = True
        if event == "line":
            running[id(frame)] = step
        elif event == "return":
            running.pop(id(frame), None)
            frames.pop(id(frame), None)
        steps.append(step)

    def same_statement(frame: types.FrameType) -> bool:
        """A statement on several lines reports each of its lines; to the reader it is one step.

        Python reports a line again where the two sides of an ``and`` or ``or`` meet, and for each round of a
        comprehension. Only a loop written on one line really runs its line more than once in a row.
        """
        now, head = running.get(id(frame)), watcher.heads.get(frame.f_lineno)
        if now is None or head is None or now["head"] != head.lineno:
            return False
        return frame.f_lineno not in watcher.short

    def tracer(frame: types.FrameType, event: str, arg: Any) -> Any:
        if frame.f_code.co_filename != FILE:
            return None
        if event == "line" and not same_statement(frame):
            record(frame, "line")
        elif event == "return":
            record(frame, "return", {"value": show(arg)})
        elif event == "exception":
            record(frame, "exception", {"exception": f"{arg[0].__name__}: {arg[1]}"})
        return tracer

    try:
        code = compile(watcher.program(), FILE, "exec")
    except SyntaxError as exc:
        result["error"] = {"type": type(exc).__name__, "message": exc.msg, "line": exc.lineno}
    else:
        real_stdout = sys.stdout
        sys.stdout = out
        sys.settrace(tracer)
        try:
            exec(code, {"__name__": "__main__", "__watch": watch})  # noqa: S102 - running the learner's code is the point
        except StepLimit:
            pass
        except BaseException as exc:
            tb = exc.__traceback__
            line = None
            while tb is not None:
                if tb.tb_frame.f_code.co_filename == FILE:
                    line = tb.tb_lineno
                tb = tb.tb_next
            result["error"] = {"type": type(exc).__name__, "message": str(exc), "line": line}
        finally:
            sys.settrace(None)
            sys.stdout = real_stdout
    for step in steps:
        watcher.about(step)
        del step["head"], step["test_line"]
    result["stdout"] = out.getvalue()
    result["memory"] = [json.loads(p) for p in pictures]
    sys.stdout.write(json.dumps(result, ensure_ascii=False))


main()
