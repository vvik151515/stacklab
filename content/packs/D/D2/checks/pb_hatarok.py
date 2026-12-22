"""D2 pb-hatarok: a kipróbálandó értékek."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_example(solution, stdout):
    """a mozi határai"""
    _eq(solution.hatarok([6, 18, 65], 0), [0, 5, 6, 17, 18, 64, 65], "hatarok([6, 18, 65], 0)")


def check_repeats(solution, stdout):
    """ismétlés nélkül, növekvő sorrendben"""
    _eq(solution.hatarok([5, 6], 0), [0, 4, 5, 6], "hatarok([5, 6], 0)")
    _eq(solution.hatarok([20, 10], 1), [1, 9, 10, 19, 20], "hatarok([20, 10], 1)")


def check_smallest(solution, stdout):
    """a legkisebb érték alatt semmi"""
    _eq(solution.hatarok([1], 1), [1], "hatarok([1], 1)")
    _eq(solution.hatarok([1], 0), [0, 1], "hatarok([1], 0)")
    _eq(solution.hatarok([], 3), [3], "hatarok([], 3)")
    _eq(solution.hatarok([0], -5), [-5, -1, 0], "hatarok([0], -5)")
