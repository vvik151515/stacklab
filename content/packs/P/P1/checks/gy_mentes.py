"""P1 gy-mentes: egy mentés átviteli ideje."""

import contextlib
import io
import re


def _rerun(solution, gb, mbit):
    with open(solution.__file__, encoding="utf-8") as f:
        source = f.read()
    source, a = re.subn(r"(?m)^mentes_gb\s*=\s*\d+", f"mentes_gb = {gb}", source, count=1)
    source, b = re.subn(r"(?m)^savszel_mbit\s*=\s*\d+", f"savszel_mbit = {mbit}", source, count=1)
    assert a == b == 1, "a program elején maradjon meg a mentes_gb = ... és a savszel_mbit = ... sor"
    names = {}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(source, "solution.py", "exec"), names)
    return names


def check_seconds(solution, stdout):
    """250 GB 100 Mbit/s-on 20 000 másodperc"""
    assert solution.masodperc == 20000, (
        f"a masodperc 20000 kellene legyen, de {solution.masodperc} lett; "
        "a bájtot 8-cal szorozva kapod a bitet, és mindkét előtag tízes alapú (1000)"
    )


def check_hours_minutes(solution, stdout):
    """5 óra 33 perc"""
    got = (solution.ora, solution.perc)
    assert got == (5, 33), f"az ora és a perc értéke (5, 33) kellene legyen, de {got} lett"
    assert "5 óra 33 perc" in stdout, f"a kimenetben az '5 óra 33 perc' szöveget vártam, ez jött: {stdout.strip()!r}"


def check_other_input(solution, stdout):
    """más adatokkal is helyes (90 GB, 1000 Mbit/s: 720 s = 0 óra 12 perc)"""
    names = _rerun(solution, 90, 1000)
    got = (names.get("masodperc"), names.get("ora"), names.get("perc"))
    assert got == (720, 0, 12), (
        f"90 GB és 1000 Mbit/s esetén (720, 0, 12) kellene, de {got} lett: a változókból számolj, ne kézzel beírt számokból"
    )
