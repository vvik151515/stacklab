"""F2 pb-torleszt: hány nap alatt fogy el."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_example(solution, stdout):
    """1 euró, naponta 10 cent"""
    _eq(solution.napok(1.0, 0.1), 10, "napok(1.0, 0.1)")


def check_others(solution, stdout):
    """más összegek"""
    _eq(solution.napok(3.0, 0.1), 30, "napok(3.0, 0.1)")
    _eq(solution.napok(0.3, 0.1), 3, "napok(0.3, 0.1)")
    _eq(solution.napok(19.99, 0.01), 1999, "napok(19.99, 0.01)")
    _eq(solution.napok(5, 2.5), 2, "napok(5, 2.5)")


def check_last(solution, stdout):
    """kisebb utolsó részlet"""
    _eq(solution.napok(1.0, 0.3), 4, "napok(1.0, 0.3)")
    _eq(solution.napok(0.05, 1.0), 1, "napok(0.05, 1.0)")


def check_nothing(solution, stdout):
    """nincs tartozás"""
    _eq(solution.napok(0, 0.1), 0, "napok(0, 0.1)")
