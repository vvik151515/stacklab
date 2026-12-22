"""I5a gy-foglalas: három félreértett mondat."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_more_than_six(solution, stdout):
    """groups of more than six are skipped"""
    _eq(solution.ultet([("a", 6), ("b", 7), ("c", 2)], 20), ["a", "c"], "ultet(hatos, hetes és kettes csoport, 20 hely)")


def check_one_seat_left(solution, stdout):
    """legalább egy hely szabad marad"""
    _eq(solution.ultet([("a", 4), ("b", 3)], 4), ["b"], "ultet(négyes és hármas csoport, 4 hely)")
    _eq(solution.ultet([("a", 4), ("b", 1), ("c", 1)], 6), ["a", "b"], "ultet(négyes és két egyes, 6 hely)")


def check_none(solution, stdout):
    """üres lista helyett None"""
    _eq(solution.ultet([("a", 4)], 4), None, "ultet(négyes csoport, 4 hely)")
    _eq(solution.ultet([], 4), None, "ultet([], 4)")
