"""F2 pb-cimek: szabad és kétszer kiosztott címek egy hálózatban."""


def _expect(solution, halozat, hossz, kiosztva, want):
    copy = list(kiosztva)
    got = solution.cimek(halozat, hossz, kiosztva)
    assert isinstance(got, tuple | list) and len(got) == 2, f"két listát várunk egy párban, de {got!r} lett"
    assert (list(got[0]), list(got[1])) == want, (
        f"cimek({halozat}, {hossz}, {copy}) értéke {want!r} kellene, de {got!r} lett"
    )
    assert kiosztva == copy, "a függvény megváltoztatta a kapott listát"


def check_example(solution, stdout):
    """a feladat példája"""
    _expect(solution, 16, 29, [17, 20, 18, 20], ([19, 21, 22], [20]))


def check_empty(solution, stdout):
    """még egyetlen címet sem osztottak ki"""
    _expect(solution, 0, 30, [], ([1, 2], []))


def check_full(solution, stdout):
    """betelt hálózat, több ütközéssel"""
    _expect(solution, 8, 30, [10, 9, 10, 9, 10], ([], [9, 10]))


def check_larger(solution, stdout):
    """nagyobb hálózat: a két szélső cím nem szabad"""
    kiosztva = list(range(66, 126))
    _expect(solution, 64, 26, kiosztva, ([65, 126], []))
