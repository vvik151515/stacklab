"""D1 pb-nevek: fájlnév, amelyből nem lesz baj."""


def _eq(solution, nev, want):
    got = solution.gond(nev)
    assert got == want, f"gond({nev!r}) értéke {want!r} kellene, de {got!r} lett"


def check_space(solution, stdout):
    """szóköz a névben"""
    _eq(solution, "heti menu.py", "szóköz")


def check_accent(solution, stdout):
    """ékezet a névben, bárhol"""
    _eq(solution, "étkezes.py", "ékezet")
    _eq(solution, "etkezés.py", "ékezet")


def check_taken(solution, stdout):
    """beépített modul neve"""
    _eq(solution, "random.py", "foglalt")
    _eq(solution, "math.py", "foglalt")
    _eq(solution, "random_jatek.py", "rendben")


def check_first_wins(solution, stdout):
    """több baj közül az első"""
    _eq(solution, "heti menü.py", "szóköz")


def check_fine(solution, stdout):
    """jó nevek"""
    _eq(solution, "etkezes.py", "rendben")
    _eq(solution, "Heti_menu-2.py", "rendben")
