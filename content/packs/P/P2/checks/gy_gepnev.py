"""P2 gy-gepnev: egy teljes gépnév rövid névre és tartományra bontva."""

import contextlib
import io
import sys

STDIN = "  Web01.Example.COM \n"


def _rerun(solution, line):
    with open(solution.__file__, encoding="utf-8") as f:
        source = f.read()
    names = {}
    old = sys.stdin
    sys.stdin = io.StringIO(line + "\n")
    try:
        with contextlib.redirect_stdout(io.StringIO()) as out:
            exec(compile(source, "solution.py", "exec"), names)
    finally:
        sys.stdin = old
    return names, out.getvalue()


def check_clean(solution, stdout):
    """a név megtisztítva: web01.example.com"""
    assert solution.nev == "web01.example.com", (
        f"a nev értéke 'web01.example.com' kellene legyen, de {solution.nev!r} lett: "
        "vágd le a szóközöket (strip) és alakítsd kisbetűssé (lower)"
    )


def check_parts(solution, stdout):
    """rövid név: web01, tartomány: example.com"""
    assert solution.rovid == "web01", f"a rovid értéke 'web01' kellene legyen, de {solution.rovid!r} lett"
    assert solution.tartomany == "example.com", (
        f"a tartomany értéke 'example.com' kellene legyen, de {solution.tartomany!r} lett: "
        "a pont utáni karaktertől indulj (pont + 1)"
    )


def check_output(solution, stdout):
    """a két sor kiírása"""
    assert "Rövid név: web01" in stdout, f"a 'Rövid név: web01' sort vártam, ez jött: {stdout.strip()!r}"
    assert "Tartomány: example.com" in stdout, f"a 'Tartomány: example.com' sort vártam, ez jött: {stdout.strip()!r}"


def check_other_name(solution, stdout):
    """más gépnévvel is helyes (Mail.corp.local)"""
    names, _ = _rerun(solution, " Mail.corp.local")
    got = (names.get("rovid"), names.get("tartomany"))
    assert got == ("mail", "corp.local"), (
        f"a ' Mail.corp.local' névre ('mail', 'corp.local') kellene, de {got} lett: "
        "a pont helyét keresd meg a find() metódussal, ne írd be kézzel"
    )
