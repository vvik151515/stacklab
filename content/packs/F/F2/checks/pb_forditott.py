"""F2 pb-forditott: a jegyek sorrendje."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_same(solution, stdout):
    """amire eddig is jó volt"""
    _eq(solution.kettes(5), "101", "kettes(5)")
    _eq(solution.kettes(9), "1001", "kettes(9)")


def check_order(solution, stdout):
    """a sorrend"""
    _eq(solution.kettes(6), "110", "kettes(6)")
    _eq(solution.kettes(200), "11001000", "kettes(200)")
    _eq(solution.kettes(1), "1", "kettes(1)")
