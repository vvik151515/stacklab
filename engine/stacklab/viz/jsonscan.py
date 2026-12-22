"""How a JSON parser reads a text, character by character.

Strings are tracked with the RFC 8259 rules: a string starts and ends at an
ASCII quotation mark (U+0022) and a backslash escapes the next character.
Typographic quotes („ U+201E, ” U+201D) are ordinary characters inside a
string. The verdict comes from the standard library's ``json.loads``, so the
reported error position is the real one.
"""

from __future__ import annotations

import json
from typing import Any

SOURCE = {"kind": "run", "label": "valódi futás: a Python json modulja"}
TYPOGRAPHIC = {"\u201e": "„ (U+201E)", "\u201d": "” (U+201D)", "\u201c": "“ (U+201C)"}


def scan(text: str) -> dict[str, Any]:
    chars: list[dict[str, Any]] = []
    in_string = escaped = False
    for i, ch in enumerate(text):
        role = "string" if in_string else "outside"
        if in_string and escaped:
            role, escaped = "escaped", False
        elif in_string and ch == "\\":
            role, escaped = "escape", True
        elif ch == '"':
            role = "close" if in_string else "open"
            in_string = not in_string
        chars.append({"i": i, "ch": ch, "role": role, "typographic": TYPOGRAPHIC.get(ch)})
    try:
        value = json.loads(text)
        verdict: dict[str, Any] = {"ok": True, "value": value}
    except json.JSONDecodeError as exc:
        verdict = {"ok": False, "message": exc.msg, "pos": exc.pos, "line": exc.lineno, "column": exc.colno}
    return {"source": SOURCE, "text": text, "chars": chars, "unclosed": in_string, "verdict": verdict}
