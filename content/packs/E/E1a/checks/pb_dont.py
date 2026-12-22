"""E1a pb-dont: az első döntő próba."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_example(solution, stdout):
    """a minta"""
    lists = [["1:10", "1:20"], ["9:58", "9:59"], ["10:02", "9:58"], ["2:00", "10:00"]]
    _eq(solution.donto(sorted, lambda x: sorted(x, key=len), lists), ["10:02", "9:58"], "az érték")


def check_none(solution, stdout):
    """nincs döntő próba"""
    _eq(solution.donto(lambda n: n * 2, lambda n: n + n, [1, 2, 3]), None, "az érték")
    _eq(solution.donto(abs, abs, []), None, "bemenetek nélkül az érték")


def check_falsy(solution, stdout):
    """a nulla is lehet döntő bemenet"""
    _eq(solution.donto(lambda n: n, lambda n: 1, [1, 0, 5]), 0, "az érték")
