"""F2 pb-alap: jegyek olvasása bármelyik alappal."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_binary(solution, stdout):
    """kettes számrendszer"""
    _eq(solution.olvas("1011", 2), 11, "olvas('1011', 2)")
    _eq(solution.olvas("11111111", 2), 255, "olvas('11111111', 2)")


def check_other(solution, stdout):
    """más alapok"""
    _eq(solution.olvas("345", 10), 345, "olvas('345', 10)")
    _eq(solution.olvas("17", 8), 15, "olvas('17', 8)")
    _eq(solution.olvas("120", 3), 15, "olvas('120', 3)")
