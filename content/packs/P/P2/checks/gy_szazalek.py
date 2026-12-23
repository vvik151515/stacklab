"""P2 gy-szazalek: két hiba egy interaktív jelentésben."""

import contextlib
import io
import sys

STDIN = "500\n365\n"


def _rerun(solution, text):
    with open(solution.__file__, encoding="utf-8") as f:
        source = f.read()
    names = {}
    old = sys.stdin
    sys.stdin = io.StringIO(text)
    try:
        with contextlib.redirect_stdout(io.StringIO()) as out:
            exec(compile(source, "solution.py", "exec"), names)
    finally:
        sys.stdin = old
    return names, out.getvalue()


def check_percentage(solution, stdout):
    """a foglaltság 73.0 (a bemenetet számmá kell alakítani)"""
    assert abs(solution.szazalek - 73.0) < 1e-9, f"a szazalek 73.0 kellene legyen, de {solution.szazalek!r} lett"


def check_format(solution, stdout):
    """a kiírás: Foglaltság: 73.0%"""
    assert "Foglaltság: 73.0%" in stdout, (
        f"a 'Foglaltság: 73.0%' sort vártam, ez jött: {stdout.strip()!r}; "
        "a tizedesjegyekhez a formátumleíró végére f kell (.1f)"
    )


def check_other_input(solution, stdout):
    """más bemenettel is helyes (250 és 100: 40.0%)"""
    names, out = _rerun(solution, "250\n100\n")
    assert "Foglaltság: 40.0%" in out, f"250 és 100 bemenetre a 'Foglaltság: 40.0%' sort vártam, ez jött: {out.strip()!r}"
    _, out = _rerun(solution, "300\n100\n")
    assert "Foglaltság: 33.3%" in out, f"300 és 100 bemenetre a 'Foglaltság: 33.3%' sort vártam, ez jött: {out.strip()!r}"
