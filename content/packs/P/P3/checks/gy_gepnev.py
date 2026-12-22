"""P3 gy-gepnev: a gépnév szétbontása pont nélküli névre is."""

import contextlib
import io
import sys

STDIN = "  Web01.Example.COM \n"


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


def check_with_dot(solution, stdout):
    """ponttal: web01 és example.com"""
    got = (solution.rovid, solution.tartomany)
    assert got == ("web01", "example.com"), f"a 'Web01.Example.COM' névre ('web01', 'example.com') kellene, de {got} lett"
    assert "Rövid név: web01" in stdout and "Tartomány: example.com" in stdout, (
        f"a két kiírt sort vártam, ez jött: {stdout.strip()!r}"
    )


def check_without_dot(solution, stdout):
    """pont nélkül: a név maga a rövid név, a tartomány (nincs)"""
    names, out = _rerun(solution, "web01\n")
    got = (names.get("rovid"), names.get("tartomany"))
    assert got == ("web01", "(nincs)"), (
        f"a 'web01' névre ('web01', '(nincs)') kellene, de {got} lett: "
        "vizsgáld meg az in operátorral, hogy van-e pont a névben"
    )
    assert "Rövid név: web01" in out and "Tartomány: (nincs)" in out, (
        f"a 'web01' névre mindkét sort ki kell írni, ez jött: {out.strip()!r}"
    )


def check_other_name(solution, stdout):
    """más ponttal írt névvel is helyes (Mail.corp.local)"""
    names, _ = _rerun(solution, " Mail.corp.local\n")
    got = (names.get("rovid"), names.get("tartomany"))
    assert got == ("mail", "corp.local"), f"a ' Mail.corp.local' névre ('mail', 'corp.local') kellene, de {got} lett"
