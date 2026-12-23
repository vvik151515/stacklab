"""P6 pb-jelentkezok: gyűjtés üres sorig, üres listával is."""

# ruff: noqa: F821 - the check runner provides run_program

STDIN = "Anna\nBence\nDóra\n\n"


def check_three(solution, stdout):
    """három név: a darabszám és az első"""
    assert "Jelentkezők: 3" in stdout, f"a 'Jelentkezők: 3' sor hiányzik, ez jött: {stdout.strip()!r}"
    assert "Első: Anna" in stdout, f"az 'Első: Anna' sor hiányzik, ez jött: {stdout.strip()!r}"
    assert "Nincs jelentkező" not in stdout, "a 'Nincs jelentkező' csak üres listánál jelenjen meg"


def check_one(solution, stdout):
    """egyetlen név"""
    out = run_program("Zita\n\n")
    assert "Jelentkezők: 1" in out and "Első: Zita" in out, (
        f"egy névnél 'Jelentkezők: 1' és 'Első: Zita' kellene, ez jött: {out.strip()!r}"
    )


def check_none(solution, stdout):
    """rögtön üres sor"""
    out = run_program("\n")
    assert "Nincs jelentkező" in out and "Jelentkezők:" not in out, (
        f"üres listánál csak a 'Nincs jelentkező' kell, ez jött: {out.strip()!r}"
    )
