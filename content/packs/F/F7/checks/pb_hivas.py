"""F7 pb-hivas: név szerinti argumentum."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_top(solution, stdout):
    """a három legjobb, csökkenő sorrendben"""
    _eq(solution.dobogo([71, 94, 88, 90, 65]), [94, 90, 88], "dobogo([71, 94, 88, 90, 65])")
    _eq(solution.dobogo([5, 9]), [9, 5], "dobogo([5, 9])")


def check_untouched(solution, stdout):
    """a kapott lista sorrendje nem változik"""
    points = [3, 1, 2]
    solution.dobogo(points)
    _eq(points, [3, 1, 2], "a lista a hívás után")
