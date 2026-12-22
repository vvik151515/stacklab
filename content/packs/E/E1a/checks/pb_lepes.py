"""E1a pb-lepes: az első eltérő lépés."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_example(solution, stdout):
    """a minta: a rendezés tér el"""
    steps = [lambda s: s.split(";"), sorted, lambda x: x[0]]
    _eq(solution.elso_elteres(steps, "10;9;30", [["10", "9", "30"], ["9", "10", "30"], "9"]), 2, "az érték")


def check_all_good(solution, stdout):
    """minden egyezik"""
    _eq(solution.elso_elteres([lambda n: n + 1, lambda n: n * 2], 3, [4, 8]), None, "az érték")
    _eq(solution.elso_elteres([], 3, []), None, "lépések nélkül az érték")


def check_first_and_last(solution, stdout):
    """az első és az utolsó lépés is lehet hibás"""
    _eq(solution.elso_elteres([lambda n: n, lambda n: n], 3, [4, 3]), 1, "az érték")
    _eq(solution.elso_elteres([lambda n: n, lambda n: 0], 3, [3, 3]), 2, "az érték")


def check_stops(solution, stdout):
    """az eltérés után nem futtat több lépést"""
    called = []
    steps = [lambda n: 0, lambda n: called.append(n)]
    _eq(solution.elso_elteres(steps, 3, [1, None]), 1, "az érték")
    assert not called, "az eltérés utáni lépést is lefuttatta"
