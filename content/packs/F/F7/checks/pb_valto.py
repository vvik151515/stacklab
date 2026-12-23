"""F7 pb-valto: visszajáró érmékben, a legnagyobbal kezdve."""

MAGYAR = [200, 100, 50, 20, 10, 5]


def _expect(solution, osszeg, ermek, want):
    before = list(ermek)
    got = [tuple(par) for par in solution.visszajaro(osszeg, ermek)]
    assert got == want, f"visszajaro({osszeg}, {before}) értéke {want!r} kellene, de {got!r} lett"
    assert ermek == before, "a függvény megváltoztatta az érmék listáját"


def check_example(solution, stdout):
    """a feladat két hívása"""
    _expect(solution, 385, MAGYAR, [(200, 1), (100, 1), (50, 1), (20, 1), (10, 1), (5, 1)])
    _expect(solution, 400, MAGYAR, [(200, 2)])


def check_many(solution, stdout):
    """több egyforma érme és kimaradó fajták"""
    _expect(solution, 945, MAGYAR, [(200, 4), (100, 1), (20, 2), (5, 1)])
    _expect(solution, 15, MAGYAR, [(10, 1), (5, 1)])


def check_other_coins(solution, stdout):
    """más ország érméi, és nincs visszajáró"""
    _expect(solution, 88, [50, 20, 10, 5, 2, 1], [(50, 1), (20, 1), (10, 1), (5, 1), (2, 1), (1, 1)])
    _expect(solution, 0, MAGYAR, [])
