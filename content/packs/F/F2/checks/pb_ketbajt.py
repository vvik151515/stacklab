"""F2 pb-ketbajt: előjeles olvasat tetszőleges hosszon."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_byte(solution, stdout):
    """egy bájt"""
    _eq(solution.elojeles(200, 8), -56, "elojeles(200, 8)")
    _eq(solution.elojeles(127, 8), 127, "elojeles(127, 8)")
    _eq(solution.elojeles(128, 8), -128, "elojeles(128, 8)")


def check_two(solution, stdout):
    """két bájt"""
    _eq(solution.elojeles(65526, 16), -10, "elojeles(65526, 16)")
    _eq(solution.elojeles(200, 16), 200, "elojeles(200, 16)")
    _eq(solution.elojeles(32767, 16), 32767, "elojeles(32767, 16)")
    _eq(solution.elojeles(32768, 16), -32768, "elojeles(32768, 16)")
