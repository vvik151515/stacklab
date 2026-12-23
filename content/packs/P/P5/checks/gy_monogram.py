"""P5 gy-monogram: a név tagjainak kezdőbetűi."""


def _expect(solution, nev, want):
    got = solution.monogram(nev)
    assert got == want, f"monogram({nev!r}) értéke {want!r} kellene, de {got!r} lett"


def check_simple(solution, stdout):
    """két és három tag, kis kezdőbetűvel is"""
    _expect(solution, "Kovács Anna", "K. A.")
    _expect(solution, "szabó márton dávid", "S. M. D.")


def check_one(solution, stdout):
    """egyetlen tag, egyetlen betű"""
    _expect(solution, "Anna", "A.")
    _expect(solution, "B", "B.")


def check_spaces(solution, stdout):
    """több szóköz a tagok közt és a széleken"""
    _expect(solution, "  szabó  márton   dávid ", "S. M. D.")


def check_empty(solution, stdout):
    """üres és csupa szóközből álló név"""
    _expect(solution, "", "")
    _expect(solution, "   ", "")
