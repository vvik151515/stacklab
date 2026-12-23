"""F2 pb-kod: három számból színkód."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_example(solution, stdout):
    """a feladat példája"""
    _eq(solution.kod(11, 90, 115), "#0B5A73", "kod(11, 90, 115)")


def check_zeros(solution, stdout):
    """kis számoknál is két jegy"""
    _eq(solution.kod(0, 0, 255), "#0000FF", "kod(0, 0, 255)")
    _eq(solution.kod(1, 16, 9), "#011009", "kod(1, 16, 9)")


def check_upper(solution, stdout):
    """nagybetűk"""
    _eq(solution.kod(255, 171, 205), "#FFABCD", "kod(255, 171, 205)")
