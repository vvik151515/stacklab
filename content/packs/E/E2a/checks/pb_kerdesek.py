"""E2a pb-kerdesek: ahol a válaszok eltérnek."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_example(solution, stdout):
    """a minta: 2.5, 2.6, 3.5"""
    _eq(solution.kerdesek(solution.VALASZOK, [2.0, 2.4, 2.5, 2.6, 3.5]), [2.5, 2.6, 3.5], "az érték")


def check_any_answer(solution, stdout):
    """bármelyik válasz lehet az eltérő"""
    first = [lambda n: 0, lambda n: n, lambda n: n]
    last = [lambda n: n, lambda n: n, lambda n: 0]
    _eq(solution.kerdesek(first, [0, 1, 2]), [1, 2], "az érték")
    _eq(solution.kerdesek(last, [0, 1, 2]), [1, 2], "az érték")
    _eq(solution.kerdesek([lambda n: n, lambda n: 0, lambda n: n], [0, 1]), [1], "az érték")


def check_agree(solution, stdout):
    """teljes egyetértés"""
    _eq(solution.kerdesek([abs, abs], [1, -1]), [], "az érték")
    _eq(solution.kerdesek([abs], [1, -1]), [], "egyetlen válasznál az érték")
