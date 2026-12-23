"""D3 gy-elso: a beérkezés sorrendje különböző eltolásokkal."""

import re

# ruff: noqa: F821 - the check runner provides ends_with


def _case(rows, want):
    out, _, left = ends_with({"jelentkezesek.txt": "\n".join(rows) + "\n"})
    assert not left, f"a program itt nem állhatna le, mégis ezzel ért véget: {left!r}"
    lines = [line for line in out.splitlines() if line.strip()]
    names = [name for line in lines for name, _ in want if name in line]
    assert names == [name for name, _ in want], f"{rows}: a sorrend {[n for n, _ in want]} kellene, ez lett: {names or lines}"
    for line, (name, moment) in zip(lines, want):
        day, time = moment.split(" ")
        assert re.search(rf"{day}[T ]{time}", line), f"{name} mellett a világidő {moment} kellene, ez a sor jött: {line!r}"


def check_given(solution, stdout):
    """a négy jelentkező"""
    rows = ["2026-05-04T09:00:12+02:00 Bence", "2026-05-04T14:31:40+09:00 Yuki", "2026-05-04T09:00:05+01:00 Oliver", "2026-05-03T23:58:00-07:00 Maria"]
    _case(rows, [("Yuki", "2026-05-04 05:31:40"), ("Maria", "2026-05-04 06:58:00"), ("Bence", "2026-05-04 07:00:12"), ("Oliver", "2026-05-04 08:00:05")])


def check_others(solution, stdout):
    """más jelentkezők, éjfél két oldalán"""
    rows = ["2026-01-01T00:10:00+01:00 Dóra", "2025-12-31T23:05:00Z Emil", "2026-01-01T08:00:00+09:00 Kenji"]
    _case(rows, [("Kenji", "2025-12-31 23:00:00"), ("Emil", "2025-12-31 23:05:00"), ("Dóra", "2025-12-31 23:10:00")])
    _case(["2026-07-01T10:00:00+05:30 Asha"], [("Asha", "2026-07-01 04:30:00")])
