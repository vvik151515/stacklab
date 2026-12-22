"""E2a pb-ellenpelda: az első eltérő bemenet."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_example(solution, stdout):
    """a minta: 2000"""
    _eq(solution.ellenpelda(solution.kapott, solution.jo, range(1901, 2100)), 2000, "az érték")


def check_none(solution, stdout):
    """nincs ellenpélda"""
    _eq(solution.ellenpelda(solution.kapott, solution.jo, range(2001, 2100)), None, "az érték")
    _eq(solution.ellenpelda(abs, abs, []), None, "bemenetek nélkül az érték")


def check_first(solution, stdout):
    """az első eltérés, akkor is, ha az a nulla"""
    _eq(solution.ellenpelda(lambda n: n, lambda n: n % 3, [2, 5, 4]), 5, "az érték")
    _eq(solution.ellenpelda(lambda n: n, lambda n: 1, [1, 0, 7]), 0, "az érték")
