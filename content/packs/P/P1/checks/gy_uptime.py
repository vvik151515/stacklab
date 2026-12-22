"""P1 gy-uptime: üzemidő napokra, órákra, percekre és másodpercekre bontva."""

import contextlib
import io
import re


def _rerun(solution, value):
    """A tanuló programja egy másik masodperc értékkel."""
    with open(solution.__file__, encoding="utf-8") as f:
        source = f.read()
    changed, n = re.subn(r"(?m)^masodperc\s*=\s*\d+", f"masodperc = {value}", source, count=1)
    assert n == 1, "a program elején maradjon meg a masodperc = ... sor, abból számolj"
    names = {}
    with contextlib.redirect_stdout(io.StringIO()) as out:
        exec(compile(changed, "solution.py", "exec"), names)
    return names, out.getvalue()


def check_values(solution, stdout):
    """200 000 másodperc: 2 nap 7 óra 33 perc 20 másodperc"""
    got = (solution.nap, solution.ora, solution.perc, solution.mp)
    assert got == (2, 7, 33, 20), (
        f"a nap, ora, perc, mp értéke (2, 7, 33, 20) kellene legyen, de {got} lett; "
        "az órákat a napok utáni maradékból, a perceket az órák utáni maradékból számold"
    )


def check_whole_numbers(solution, stdout):
    """minden érték egész szám (// és %, nem /)"""
    for name in ("nap", "ora", "perc", "mp"):
        value = getattr(solution, name)
        assert type(value) is int, f"a {name} értéke {value!r}, ami nem egész szám: a / helyett // kell"


def check_output(solution, stdout):
    """a kiírás: 2 nap 7 óra 33 perc 20 másodperc"""
    assert "2 nap 7 óra 33 perc 20 másodperc" in stdout, (
        f"a kimenetben a '2 nap 7 óra 33 perc 20 másodperc' sort vártam, ez jött: {stdout.strip()!r}"
    )


def check_other_input(solution, stdout):
    """más üzemidővel is helyes (90061 másodperc = 1 nap 1 óra 1 perc 1 másodperc)"""
    names, _ = _rerun(solution, 90061)
    got = (names.get("nap"), names.get("ora"), names.get("perc"), names.get("mp"))
    assert got == (1, 1, 1, 1), (
        f"masodperc = 90061 esetén (1, 1, 1, 1) kellene, de {got} lett: "
        "a számokat a masodperc változóból számold, ne írd be kézzel"
    )
