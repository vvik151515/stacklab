# Runs inside the sandbox: executes learner.py under sys.settrace and prints
# one JSON document with every step. Kept free of stacklab imports on purpose.
import ast
import builtins
import io
import json
import keyword
import re
import sys
import types
from collections.abc import Iterator, Mapping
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
PLAIN = (*BOXES, bool, int, float, complex, str, bytes, range, type(None))  # asking these for truth runs no program
WATCH, TRUTH = "__watch__", "__truth__"  # a name that ends in __ stays the same inside a class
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
    printed, sys.stdout = sys.stdout, io.StringIO()  # what a __repr__ prints for us is not the program's output
    try:
        text = repr(value)
    except Exception as exc:  # a broken __repr__ must not stop the trace
        text = f"<repr hiba: {type(exc).__name__}>"
    finally:
        sys.stdout = printed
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

    A watched program does what it does alone (casebook C080). An object may run code when it is asked whether it
    is true, so it is asked as often as without us: nothing is wrapped around an ``and``, an ``or`` and a
    conditional expression, whose value is one of their parts, and the condition of an ``if`` goes on as a plain
    ``True`` or ``False``.
    """

    def __init__(self, source: str) -> None:
        self.source = source
        self.starts = [0]
        for line in source.splitlines(keepends=True):
            self.starts.append(self.starts[-1] + len(line))
        self.lines = source.splitlines()
        self.parts: list[ast.expr] = []
        self.quiet: set[int] = set()  # values as written: no calculation to show
        self.hands_on: dict[int, bool] = {}  # a part whose value can become that of the whole -> is it the last one
        self.parents: dict[int, int] = {}
        self.heads: dict[int, ast.stmt] = {}  # line -> the statement whose own lines it is on
        self.short: set[int] = set()  # lines with a whole loop on them
        self.roots: dict[int, int] = {}  # line of a statement -> the part that is its whole expression
        self.own: dict[int, range] = {}  # line of a statement -> all of its parts

    def at(self, line: int, col: int) -> int:
        """Python counts columns in bytes; the source is text."""
        return self.starts[line - 1] + len(self.lines[line - 1].encode()[:col].decode())

    def span(self, node: ast.expr) -> tuple[int, int]:
        return self.at(node.lineno, node.col_offset), self.at(node.end_lineno or 0, node.end_col_offset or 0)

    def wrap(self, node: Any, parent: int = -1, needed: bool = False, asked: bool = False) -> Any:
        """``needed``: watched whatever it is. ``asked``: an ``if`` or a ``while`` decides by its truth."""
        if isinstance(node, ast.keyword | ast.Starred | ast.FormattedValue):
            node.value = self.wrap(node.value, parent)
            return node
        named = isinstance(node, ast.Name | ast.Attribute) and isinstance(node.ctx, ast.Load)
        literal = isinstance(node, ast.Constant) or (
            isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub) and isinstance(node.operand, ast.Constant)
        )
        k = parent
        calculates = named or (isinstance(node, OPERATIONS) and not literal)
        if calculates or needed:
            k = len(self.parts)
            self.parts.append(node)
            self.parents[k] = parent
            if not calculates:
                self.quiet.add(k)
        if not literal and not named:
            self.inside(node, k, asked)
        if not (calculates or needed) or isinstance(node, ast.BoolOp | ast.IfExp):
            return node
        call = ast.Call(ast.Name(TRUTH if asked else WATCH, ast.Load()), [ast.Constant(k), node], [])
        for new in (call, call.func, call.args[0]):
            ast.copy_location(new, node)
        return call

    def inside(self, node: Any, k: int, asked: bool) -> None:
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Attribute):
                node.func.value = self.wrap(node.func.value, k)
            node.args = [self.wrap(a, k) for a in node.args]
            node.keywords = [self.wrap(a, k) for a in node.keywords]
        elif isinstance(node, ast.BinOp):
            node.left, node.right = self.wrap(node.left, k), self.wrap(node.right, k)
        elif isinstance(node, ast.UnaryOp):
            node.operand = self.wrap(node.operand, k, asked=asked and isinstance(node.op, ast.Not))
        elif isinstance(node, ast.BoolOp):
            node.values = [self._handed_on(v, k, v is node.values[-1], asked) for v in node.values]
        elif isinstance(node, ast.Compare):
            node.left, node.comparators = self.wrap(node.left, k), [self.wrap(c, k) for c in node.comparators]
        elif isinstance(node, ast.IfExp):
            node.test = self.wrap(node.test, k)
            node.body, node.orelse = (self._handed_on(v, k, True, asked) for v in (node.body, node.orelse))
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
        elif isinstance(node, ast.NamedExpr):
            node.value = self.wrap(node.value, k)

    def _handed_on(self, node: ast.expr, whole: int, last: bool, asked: bool) -> Any:
        self.hands_on[len(self.parts)] = last
        return self.wrap(node, whole, needed=True, asked=asked)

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
                decides = isinstance(stmt, ast.If | ast.While)
                whole = decides or isinstance(stmt, ast.AugAssign)
                setattr(stmt, field, self.wrap(expr, needed=whole, asked=decides))
                self.own[stmt.lineno] = range(first, len(self.parts))
                self.roots.pop(stmt.lineno, None)
                if whole:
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

    def complete(self, calc: list[tuple[int, dict[str, Any]]], cut: bool) -> list[tuple[int, dict[str, Any]]]:
        """The recorded values with those of the ``and``, ``or`` and conditional expressions, at their place."""
        out = []
        for n, (k, value) in enumerate(calc):
            out.append((k, value))
            while k in self.hands_on and self._ends(k, value, calc[n + 1 :], cut):
                k = self.parents[k]
                out.append((k, value))
        return out

    def _ends(self, k: int, value: dict[str, Any], later: list[tuple[int, dict[str, Any]]], cut: bool) -> bool:
        """Is the ``and`` or ``or`` finished with this part, or does Python look at the next one?"""
        whole = self.parts[self.parents[k]]
        if self.hands_on[k]:
            return True
        if isinstance(whole, ast.BoolOp) and "truth" in value:
            return bool(value["truth"]) == isinstance(whole.op, ast.Or)
        return not self._under(later[0][0], self.parents[k]) if later else not cut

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
        own = self.own.get(line, range(0))
        for k in own:
            node = self.parts[k]
            if k in seen and isinstance(node, ast.BoolOp | ast.IfExp):
                why = "if" if isinstance(node, ast.IfExp) else "and" if isinstance(node.op, ast.And) else "or"
                out += [
                    {"skipped": self._text(*self.span(self.parts[j]), []), "why": why}
                    for j in self._below(k)
                    if not self._touched(j, seen)
                ]
        if failed:
            stuck = [k for k in own if k not in seen and k not in self.quiet]
            stuck = [k for k in stuck if all(j in seen for j in self._below(k))]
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
        failed = bool(step.pop("failed", False))
        calc = self.complete(calc, failed or len(calc) >= MAX_CALC or bool(step.pop("unfinished", False)))
        rows = self.rows(calc, stmt.lineno, failed)
        if rows:
            step["rows"] = rows
        if isinstance(stmt, ast.If | ast.While) and "truth" in step:
            step["test"] = step["truth"]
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


def in_program(frame: types.FrameType | None) -> Iterator[types.FrameType]:
    """The frames of the learner's own code, the innermost first."""
    while frame is not None:
        if frame.f_code.co_filename == FILE:
            yield frame
        frame = frame.f_back


def name_of(frame: types.FrameType) -> str:
    return "<modul>" if frame.f_code.co_name == "<module>" else frame.f_code.co_name


def seen(names: Mapping[str, object]) -> list[tuple[str, object]]:
    return [(k, v) for k, v in names.items() if visible(k, v)]


class Recorder:
    """Runs the program once and writes down a step for every line, return and exception."""

    def __init__(self, source: str) -> None:
        self.watcher = Watcher(source)
        self.out = io.StringIO()
        self.steps: list[dict[str, Any]] = []
        self.truncated = False
        self.running: dict[int, dict[str, Any]] = {}  # frame -> its step that runs now
        self.frames: dict[int, int] = {}  # frame -> its number; a frame that ended gives its number up
        self.pictures: dict[str, int] = {}  # drawn memory -> its number
        self.aside = False  # looking at an object may run its methods: those are not steps of the program

    # --- the values of the parts, reported by the calls that Watcher put into the program ---

    def _note(self, k: int, value: Any) -> tuple[dict[str, Any] | None, dict[str, Any]]:
        """Records the value of a part. Returns the step it belongs to, and what is shown of the value."""
        step = self.running.get(id(sys._getframe(2)))
        if step is None or len(step["calc"]) >= MAX_CALC:
            return step, {}
        self.aside = True
        try:
            shown = show(value)
        finally:
            self.aside = False
        if type(value) in PLAIN:
            shown["truth"] = bool(value)
        step["calc"].append((k, shown))
        return step, shown

    def watch(self, k: int, value: Any) -> Any:
        self._note(k, value)
        return value

    def truth(self, k: int, value: Any) -> bool:
        step, shown = self._note(k, value)
        answer = bool(value)
        if step is not None:
            step["truth"] = shown["truth"] = answer  # the last one asked decides
        return answer

    # --- the steps ---

    def _memory(self, frame: types.FrameType) -> int | None:
        """The picture is the same for many steps, so every one of them is stored once."""
        chain = [
            (name_of(f), [(k, v) for k, v in seen(f.f_locals) if not isinstance(v, (types.FunctionType, type))])
            for f in in_program(frame)
        ]
        drawn = picture(chain[::-1])
        if drawn is None:
            return None
        return self.pictures.setdefault(json.dumps(drawn, ensure_ascii=False), len(self.pictures))

    def _record(self, frame: types.FrameType, event: str, extra: dict[str, Any] | None = None) -> None:
        if len(self.steps) >= MAX_STEPS:
            self.truncated = True
            raise StepLimit
        own = seen(frame.f_locals)
        outer = seen(frame.f_globals) if frame.f_locals is not frame.f_globals else []
        shown = [show(v) for _, v in own + outer]
        mark_shared(own + outer, shown)
        stack = [name_of(f) for f in in_program(frame)][::-1]
        step: dict[str, Any] = {
            "line": frame.f_lineno,
            "event": event,
            "frame": self.frames.setdefault(id(frame), len(self.frames) + len(self.steps)),
            "calc": [],
            "function": stack[-1],
            "stack": stack,
            "locals": {k: s for (k, _), s in zip(own, shown, strict=False)},
            "stdout_len": len(self.out.getvalue()),
            "memory": self._memory(frame),
        }
        if frame.f_code.co_name != "<module>":
            step["globals"] = {k: s for (k, _), s in zip(outer, shown[len(own) :], strict=True)}
        step.update(extra or {})
        head = self.watcher.heads.get(frame.f_lineno)
        step["head"] = head.lineno if head else 0
        step["test_line"] = isinstance(head, ast.If | ast.While)
        self._now(frame, event, step)
        self.steps.append(step)

    def _now(self, frame: types.FrameType, event: str, step: dict[str, Any]) -> None:
        """Which step runs in which frame."""
        if event == "line":
            self.running[id(frame)] = step
        elif event == "return":
            self.running.pop(id(frame), None)
            self.frames.pop(id(frame), None)
        elif event == "exception" and id(frame) in self.running:
            self.running[id(frame)]["failed"] = True

    def _same_statement(self, frame: types.FrameType) -> bool:
        """A statement on several lines reports each of its lines; to the reader it is one step.

        Python reports a line again where the two sides of an ``and`` or ``or`` meet, and for each round of a
        comprehension. Only a loop written on one line really runs its line more than once in a row.
        """
        now, head = self.running.get(id(frame)), self.watcher.heads.get(frame.f_lineno)
        if now is None or head is None or now["head"] != head.lineno:
            return False
        return frame.f_lineno not in self.watcher.short

    def _event(self, frame: types.FrameType, event: str, arg: Any) -> Any:
        """Python calls this before every line, and at every return and exception (``sys.settrace``)."""
        if frame.f_code.co_filename != FILE or self.aside:
            return None
        if event == "line" and not self._same_statement(frame):
            self._record(frame, "line")
        elif event == "return":
            self._record(frame, "return", {"value": show(arg)})
        elif event == "exception":
            self._record(frame, "exception", {"exception": f"{arg[0].__name__}: {arg[1]}"})
        return self._event

    # --- the whole run ---

    def run(self) -> dict[str, Any]:
        error = None
        try:
            code = compile(self.watcher.program(), FILE, "exec")
        except SyntaxError as exc:
            error = {"type": type(exc).__name__, "message": exc.msg, "line": exc.lineno}
        else:
            error = self._execute(code)
        for step in self.running.values() if self.truncated else ():
            step["unfinished"] = True
        for step in self.steps:
            self.watcher.about(step)
            del step["head"], step["test_line"]
        return {
            "steps": self.steps,
            "stdout": self.out.getvalue(),
            "error": error,
            "truncated": self.truncated,
            "memory": [json.loads(p) for p in self.pictures],
        }

    def _execute(self, code: types.CodeType) -> dict[str, Any] | None:
        """Runs the program; what stopped it, if anything did."""
        real_stdout = sys.stdout
        sys.stdout = self.out
        setattr(builtins, WATCH, self.watch)
        setattr(builtins, TRUTH, self.truth)
        sys.settrace(self._event)
        try:
            exec(code, {"__name__": "__main__"})  # noqa: S102 - running the learner's code is the point
        except StepLimit:
            return None
        except BaseException as exc:
            line = None
            tb = exc.__traceback__
            while tb is not None:
                if tb.tb_frame.f_code.co_filename == FILE:
                    line = tb.tb_lineno
                tb = tb.tb_next
            return {"type": type(exc).__name__, "message": str(exc), "line": line}
        finally:
            sys.settrace(None)
            sys.stdout = real_stdout
        return None


def main() -> None:
    with open(FILE, encoding="utf-8") as f:
        source = f.read()
    sys.stdout.write(json.dumps(Recorder(source).run(), ensure_ascii=False))


main()
