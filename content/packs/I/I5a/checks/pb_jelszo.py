"""I5a pb-jelszo: at least, fewer than, more than."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def _of(length, digits):
    return "1" * digits + "a" * (length - digits)


def check_length(solution, stdout):
    """hossz: at least 8, fewer than 64"""
    for n, want in ((7, False), (8, True), (63, True), (64, False), (65, False)):
        _eq(solution.jo_jelszo(_of(n, 3)), want, f"jo_jelszo({n} betű, köztük 3 számjegy)")


def check_digits(solution, stdout):
    """számjegyek: more than one"""
    for digits, want in ((0, False), (1, False), (2, True), (3, True)):
        _eq(solution.jo_jelszo(_of(12, digits)), want, f"jo_jelszo(12 betű, köztük {digits} számjegy)")
