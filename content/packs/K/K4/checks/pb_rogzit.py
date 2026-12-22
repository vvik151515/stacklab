"""K4 pb-rogzit: mostani eredmények mentése és összevetése."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_example(solution, stdout):
    """a minta: a 10 és a 11 szál változott"""
    saved = solution.rogzit(solution.regi, [0, 1, 9, 10, 11])
    _eq(saved, [(0, 0), (1, 500), (9, 4500), (10, 5000), (11, 5500)], "a rogzit")
    _eq(solution.elteresek(solution.uj, saved), [(10, 5000, 4500), (11, 5500, 4950)], "az elteresek")


def check_same(solution, stdout):
    """nincs eltérés"""
    _eq(solution.elteresek(abs, solution.rogzit(abs, [-1, 0, 2])), [], "azonos függvénynél az elteresek")
    _eq(solution.rogzit(abs, []), [], "bemenet nélkül a rogzit")
    _eq(solution.elteresek(abs, []), [], "rögzített pár nélkül az elteresek")


def check_other_types(solution, stdout):
    """szöveggel és hamis értékekkel is"""
    saved = solution.rogzit(str.strip, ["", " a"])
    _eq(solution.elteresek(str.upper, saved), [(" a", "a", " A")], "az elteresek")
    _eq(solution.elteresek(lambda n: None, [(1, 0), (2, None)]), [(1, 0, None)], "az elteresek")
