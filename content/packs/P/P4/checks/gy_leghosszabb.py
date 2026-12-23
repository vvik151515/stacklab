"""P4 gy-leghosszabb: hány sor, hányadik a leghosszabb, és mekkora."""

# ruff: noqa: F821 - the check runner provides run_program
STDIN = "Jegy\n  Budapest - Pécs\n2. osztály\n\n"


def _last(lines):
    out = run_program("".join(f"{x}\n" for x in lines) + "\n")
    return out.replace("> ", "").strip()


def _expect(lines, want):
    got = _last(lines)
    assert got.endswith(want), f"ezekre a sorokra: {lines}, ez kellene: {want!r}; ez jött: {got!r}"


def check_sample(solution, stdout):
    """a leghosszabb nem az első és nem az utolsó"""
    _expect(["Jegy", "Budapest - Pécs", "2. osztály"], "3 sor, a leghosszabb a 2., 15 karakter")


def check_order(solution, stdout):
    """az első vagy az utolsó a leghosszabb, és egyetlen sor"""
    _expect(["aaaa", "bb", "c"], "3 sor, a leghosszabb a 1., 4 karakter")
    _expect(["a", "bb", "cccc"], "3 sor, a leghosszabb a 3., 4 karakter")
    _expect(["x"], "1 sor, a leghosszabb a 1., 1 karakter")


def check_tie(solution, stdout):
    """egyforma hosszúnál az első számít"""
    _expect(["ab", "cde", "fgh"], "3 sor, a leghosszabb a 2., 3 karakter")


def check_spaces(solution, stdout):
    """a szóközök is helyet foglalnak"""
    _expect(["abc", "    d"], "2 sor, a leghosszabb a 2., 5 karakter")


def check_empty(solution, stdout):
    """rögtön üres sor"""
    got = _last([])
    assert got.endswith("Nincs szöveg.") and "karakter" not in got, f"csak ez kellene: Nincs szöveg.; ez jött: {got!r}"
