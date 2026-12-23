"""F2 pb-lampak: átváltás és számolás."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_on(solution, stdout):
    """felkapcsol"""
    _eq(solution.kapcsol(0, 3), 8, "kapcsol(0, 3)")
    _eq(solution.kapcsol(8, 0), 9, "kapcsol(8, 0)")
    _eq(solution.kapcsol(1, 7), 129, "kapcsol(1, 7)")


def check_off(solution, stdout):
    """lekapcsol, és a többi marad"""
    _eq(solution.kapcsol(8, 3), 0, "kapcsol(8, 3)")
    _eq(solution.kapcsol(255, 7), 127, "kapcsol(255, 7)")
    _eq(solution.kapcsol(9, 0), 8, "kapcsol(9, 0)")


def check_count(solution, stdout):
    """hány lámpa ég"""
    _eq(solution.hany_eg(0), 0, "hany_eg(0)")
    _eq(solution.hany_eg(200), 3, "hany_eg(200)")
    _eq(solution.hany_eg(255), 8, "hany_eg(255)")
    _eq(solution.hany_eg(128), 1, "hany_eg(128)")
    _eq(solution.hany_eg(1), 1, "hany_eg(1)")
