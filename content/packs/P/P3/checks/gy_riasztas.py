"""P3 gy-riasztas: két csendes hiba egy riasztóban (sorrend, or)."""

import contextlib
import io
import sys

STDIN = "95\n"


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


def check_critical(solution, stdout):
    """95%: KRITIKUS és értesítés"""
    assert solution.allapot == "KRITIKUS", (
        f"95%-ra KRITIKUS kellene, de {solution.allapot!r} lett: melyik feltétel igaz elsőként?"
    )
    assert "Értesítés küldése" in stdout, f"KRITIKUS állapotban értesítés kell, ez jött: {stdout.strip()!r}"


def check_boundaries(solution, stdout):
    """a határértékek: 90 KRITIKUS, 89 és 80 FIGYELEM, 79 OK"""
    for text, want in (("90\n", "KRITIKUS"), ("89\n", "FIGYELEM"), ("80\n", "FIGYELEM"), ("79\n", "OK")):
        names, _ = _rerun(solution, text)
        assert names.get("allapot") == want, f"{text.strip()}%-ra {want} kellene, de {names.get('allapot')!r} lett"


def check_no_alert_when_ok(solution, stdout):
    """OK állapotban (50%) nincs értesítés, FIGYELEM-nél (85%) van"""
    _, out = _rerun(solution, "50\n")
    assert "Állapot: OK" in out, f"50%-ra 'Állapot: OK' kellene, ez jött: {out.strip()!r}"
    assert "Értesítés" not in out, (
        "50%-ra (OK) nem kellene értesítés, de megjelent: hogyan olvassa a Python az "
        "allapot == \"FIGYELEM\" or \"KRITIKUS\" feltételt?"
    )
    _, out = _rerun(solution, "85\n")
    assert "Értesítés küldése" in out, f"85%-ra (FIGYELEM) értesítés kell, ez jött: {out.strip()!r}"
