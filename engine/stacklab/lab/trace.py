"""Step-by-step execution: run code once under a tracer, return every step.

Stepping back is replaying the recorded steps, so it is exact and needs no
second run.
"""

from __future__ import annotations

import json
from collections.abc import Mapping
from pathlib import Path
from typing import Any

from stacklab.lab import errors, sandbox

MAX_RECORDING = 20_000_000
TRACER = (Path(__file__).parent / "_tracer.py").read_text(encoding="utf-8")


def views(steps: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """What the page shows: one view per line that ran, with the variables **after** it.

    Python reports a line before it runs. Shown like that, the value a line has just calculated appears one step
    later, next to another line (casebook C068). A line that calls a function of the program gets two views: one
    when it goes in, and one when it is back and finished.
    """
    following: dict[int, int] = {}
    last: dict[int, int] = {}
    for i in reversed(range(len(steps))):
        if steps[i]["frame"] in last:
            following[i] = last[steps[i]["frame"]]
        last[steps[i]["frame"]] = i
    out: list[dict[str, Any]] = []
    waiting: dict[int, dict[str, Any]] = {}  # step at which a line that called a function is finished

    def finished(s: dict[str, Any], after: dict[str, Any], phase: str) -> dict[str, Any]:
        keep = ("line", "function", "stack", "kind", "test", "skip")
        rows: list[dict[str, Any]] = list(s.get("rows", []))
        view: dict[str, Any] = {k: s[k] for k in keep if k in s} | {"phase": phase, "rows": rows}
        view |= {k: after[k] for k in ("locals", "globals", "stdout_len", "memory") if k in after}
        # the state before the line: what a changed name stood for
        now = after["locals"]
        view["before"] = {k: v["repr"] for k, v in s["locals"].items() if k in now and now[k]["repr"] != v["repr"]}
        if after["event"] == "exception":
            view["exception"] = after["exception"]
        elif after["event"] == "return" and s["function"] != "<modul>":
            view["value"] = after["value"]
        if "grows" in s and "exception" not in view:
            name, sign, by = s["grows"]
            old, new = (x["locals"].get(name, {}).get("repr", "") for x in (s, after))
            if old and by and len(old) <= 40 and len(new) <= 40:
                rows.append({"expr": f"{old} {sign} {by}", "value": new})
        if "body" in s:
            first, end = s["body"]
            view["loop"] = "next" if after is not s and first <= after["line"] <= end else "done"
        return view

    for i, s in enumerate(steps):
        if i in waiting:
            out.append(finished(waiting.pop(i), s, "back"))
        if s["event"] != "line":
            continue
        j = following.get(i)
        if j is None:  # the recording ends here
            out.append(finished(s, s, "whole") | {"rows": s.get("rows", [])})
        elif j == i + 1:
            out.append(finished(s, steps[j], "whole"))
        else:
            into: dict[str, Any] = finished(s, s, "into") | {"rows": [], "calls": steps[i + 1]["function"]}
            out.append({k: v for k, v in into.items() if k not in ("test", "skip", "loop")})
            waiting[j] = s
    return out


def trace(
    code: str, timeout: float = 5.0, stdin: str = "", files: Mapping[str, str | bytes] | None = None
) -> dict[str, Any]:
    placed = {**(files or {}), "tracer.py": TRACER, "learner.py": code}
    # the recording is not the program's output: 500 steps with their variables are longer than what a program may print
    run = sandbox.run_files(placed, "tracer.py", timeout, stdin, max_output=MAX_RECORDING)
    if run.timed_out:
        return {
            "steps": [],
            "views": [],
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
    data["views"] = views(data["steps"])
    if data.get("error"):
        data["explanation"] = errors.explain_type(
            str(data["error"].get("type")), str(data["error"].get("message") or "")
        )
    return data
