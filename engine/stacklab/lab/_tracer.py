# Runs inside the sandbox: executes learner.py under sys.settrace and prints
# one JSON document with every step. Kept free of stacklab imports on purpose.
import io
import json
import sys
import types
from typing import Any

MAX_STEPS = 500
MAX_REPR = 120
FILE = "learner.py"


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


def main() -> None:
    with open(FILE, encoding="utf-8") as f:
        source = f.read()
    out = io.StringIO()
    steps: list[dict[str, Any]] = []
    result: dict[str, Any] = {"steps": steps, "stdout": "", "error": None, "truncated": False}

    def stack_of(frame: types.FrameType | None) -> list[str]:
        names: list[str] = []
        while frame is not None:
            if frame.f_code.co_filename == FILE:
                names.append("<modul>" if frame.f_code.co_name == "<module>" else frame.f_code.co_name)
            frame = frame.f_back
        return list(reversed(names))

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
            "function": stack_of(frame)[-1],
            "stack": stack_of(frame),
            "locals": {k: s for (k, _), s in zip(own, shown, strict=False)},
            "stdout_len": len(out.getvalue()),
        }
        if frame.f_code.co_name != "<module>":
            step["globals"] = {k: s for (k, _), s in zip(outer, shown[len(own) :], strict=True)}
        if extra:
            step.update(extra)
        steps.append(step)

    def tracer(frame: types.FrameType, event: str, arg: Any) -> Any:
        if frame.f_code.co_filename != FILE:
            return None
        if event == "line":
            record(frame, "line")
        elif event == "return":
            record(frame, "return", {"value": show(arg)})
        elif event == "exception":
            record(frame, "exception", {"exception": f"{arg[0].__name__}: {arg[1]}"})
        return tracer

    try:
        code = compile(source, FILE, "exec")
    except SyntaxError as exc:
        result["error"] = {"type": "SyntaxError", "message": exc.msg, "line": exc.lineno}
    else:
        real_stdout = sys.stdout
        sys.stdout = out
        sys.settrace(tracer)
        try:
            exec(code, {"__name__": "__main__"})  # noqa: S102 - running the learner's code is the point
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
    result["stdout"] = out.getvalue()
    sys.stdout.write(json.dumps(result, ensure_ascii=False))


main()
