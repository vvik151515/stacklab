"""``vary="szazalek:0:100:5, nev:web01|db01, zarolva:False|True"``: values the reader changes on the spot (ADR 0032).

The page writes the chosen value into the program and runs it at once. ``web/src/knobs.ts`` does the same there.
"""

from __future__ import annotations

import ast
import json
import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Knob:
    name: str
    options: tuple[str, ...] = ()  # texts to choose from; empty for a number
    low: str = ""
    high: str = ""
    step: str = "1"

    def samples(self) -> list[str]:
        """The values QA tries: every text, or both ends and the middle of the range."""
        if set(self.options) == {"False", "True"}:
            return list(self.options)
        if self.options:
            return [json.dumps(o, ensure_ascii=False) for o in self.options]
        places = max(len(x.partition(".")[2]) for x in (self.low, self.high, self.step))
        low, high, step = float(self.low), float(self.high), float(self.step)
        middle = low + step * round((high - low) / 2 / step)
        return [f"{v:.{places}f}" for v in (low, middle, high)]


def parse(spec: str) -> list[Knob]:
    """Raises ``ValueError`` with the reason when the text is not a list of knobs."""
    out = []
    for part in filter(None, (s.strip() for s in spec.split(","))):
        name, _, rest = part.partition(":")
        if not name.isidentifier() or not rest:
            raise ValueError(f"{part!r}: write name:min:max[:step] or name:text|text")
        if "|" in rest:
            out.append(Knob(name, tuple(rest.split("|"))))
            continue
        numbers = rest.split(":")
        if not 2 <= len(numbers) <= 3 or not all(re.fullmatch(r"-?\d+(\.\d+)?", n) for n in numbers):
            raise ValueError(f"{part!r}: write name:min:max[:step] or name:text|text")
        if float(numbers[0]) >= float(numbers[1]):
            raise ValueError(f"{part!r}: the range is empty")
        out.append(Knob(name, (), *numbers))
    return out


def with_value(code: str, name: str, value: str) -> str:
    """The program with another starting value; the name must get a plain value on exactly one line of its own."""
    lines = code.split("\n")
    at = [
        n
        for n in ast.parse(code).body
        if isinstance(n, ast.Assign)
        and len(n.targets) == 1
        and isinstance(n.targets[0], ast.Name)
        and n.targets[0].id == name
        and isinstance(n.value, ast.Constant | ast.UnaryOp)
    ]
    if len(at) != 1:
        raise ValueError(f"{name}: the program must give it a plain value exactly once, found {len(at)}")
    row, end = at[0].lineno - 1, at[0].end_col_offset or 0
    line = lines[row].encode()
    lines[row] = f"{name} = {value}{line[end:].decode()}"
    return "\n".join(lines)
