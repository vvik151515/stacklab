"""P4 gy-futas: kilométeridők összege óra:perc:másodperc alakban."""

import contextlib
import io
import sys

STDIN = "5:40\n6:05\n5:35\n\n"


def _expect(solution, lines, want):
    with open(solution.__file__, encoding="utf-8") as f:
        source = f.read()
    old = sys.stdin
    sys.stdin = io.StringIO("\n".join(lines) + "\n\n")
    try:
        with contextlib.redirect_stdout(io.StringIO()) as out:
            exec(compile(source, "solution.py", "exec"), {})
    finally:
        sys.stdin = old
    got = out.getvalue().strip()
    assert got.endswith(want) and not got.endswith("-" + want), (
        f"a {lines} időkre ezt vártam: {want!r}; ez jött: {got!r}"
    )


def check_sample(solution, stdout):
    """a feladat három ideje: 0:17:20"""
    _expect(solution, ["5:40", "6:05", "5:35"], "3 km, összesen 0:17:20")


def check_two_digits(solution, stdout):
    """a perc és a másodperc mindig két számjegy"""
    _expect(solution, ["4:01", "3:04"], "2 km, összesen 0:07:05")


def check_hours(solution, stdout):
    """egy óránál hosszabb idő, és a pontos egész óra"""
    _expect(solution, ["35:10", "40:20"], "2 km, összesen 1:15:30")
    _expect(solution, ["29:30", "30:30"], "2 km, összesen 1:00:00")


def check_empty(solution, stdout):
    """rögtön üres sor: 0 km"""
    _expect(solution, [], "0 km, összesen 0:00:00")
