"""P3 gy-mentesnap: minden hetedik nap teljes mentés, a többin a hátralévő napok."""

import contextlib
import io
import sys

STDIN = "11\n"
FULL = "Teljes mentés."
BAD = "Hibás sorszám."


def _run(solution, text):
    with open(solution.__file__, encoding="utf-8") as f:
        source = f.read()
    old = sys.stdin
    sys.stdin = io.StringIO(text + "\n")
    try:
        with contextlib.redirect_stdout(io.StringIO()) as out:
            exec(compile(source, "solution.py", "exec"), {})
    except ValueError as exc:
        raise AssertionError(f"a {text!r} bemenetre a program ValueError hibával leállt ({exc})") from None
    finally:
        sys.stdin = old
    return out.getvalue()


def _expect(solution, text, want):
    out = _run(solution, text)
    assert out.strip().endswith(want), f"a {text!r} bemenetre ezt vártam: {want!r}; ez jött: {out.strip()!r}"


def _rest(n):
    return f"Változások mentése, {n} nap a teljes mentésig."


def check_full_days(solution, stdout):
    """a teljes mentés napjai: 7, 14, 28 és 2100"""
    for text in ("7", " 14 ", "28", "2100"):
        _expect(solution, text, FULL)


def check_days_left(solution, stdout):
    """más napokon a hátralévő napok száma"""
    for text, n in (("11", 3), ("1", 6), ("6", 1), ("8", 6), ("2099", 1)):
        _expect(solution, text, _rest(n))


def check_bad_input(solution, stdout):
    """0, szöveg, üres sor: hibás sorszám"""
    for text in ("0", "hét", "-7", ""):
        _expect(solution, text, BAD)
