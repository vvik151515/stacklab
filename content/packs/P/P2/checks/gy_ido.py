"""P2 gy-ido: eltelt és hátralévő másodpercek egy időpontból."""

import contextlib
import io
import sys

STDIN = "03:14:07\n"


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


def check_values(solution, stdout):
    """03:14:07: 11647 eltelt, 74753 hátra"""
    got = (solution.eltelt, solution.hatra)
    assert got == (11647, 74753), (
        f"az eltelt és a hatra értéke (11647, 74753) kellene legyen, de {got!r} lett; "
        "a szeleteket int()-tel alakítsd számmá, és óra * 3600 + perc * 60 + mp"
    )


def check_output(solution, stdout):
    """a kiírás"""
    want = "11647 másodperc telt el éjfél óta, 74753 van hátra."
    assert want in stdout and f"-{want}" not in stdout, f"ezt a sort vártam: {want!r}; ez jött: {stdout.strip()!r}"


def check_other_times(solution, stdout):
    """más időpontokkal is helyes (23:59:59 és 00:00:00)"""
    for text, want in (("23:59:59\n", (86399, 1)), ("00:00:00\n", (0, 86400))):
        names, _ = _rerun(solution, text)
        got = (names.get("eltelt"), names.get("hatra"))
        assert got == want, f"a {text.strip()} időpontra {want} kellene, de {got} lett"
