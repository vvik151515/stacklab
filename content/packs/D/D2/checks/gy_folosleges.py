"""D2 gy-folosleges: önmagában elhagyható esetek."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


BAD = {"mindig páros": lambda n: True, "a nulla kimarad": lambda n: n % 2 == 0 and n != 0}


def check_example(solution, stdout):
    """a minta"""
    _eq(solution.folosleges([(0, True), (2, True), (3, False)], BAD), [(2, True)], "a minta")


def check_pairs(solution, stdout):
    """két eset, amely ugyanazt fogja meg: egyenként mindkettő elhagyható"""
    _eq(solution.folosleges([(3, False), (0, True), (5, False)], BAD), [(3, False), (5, False)], "az érték")
    _eq(solution.folosleges([(3, False), (3, False)], BAD), [(3, False), (3, False)], "két egyforma esetnél az érték")


def check_edges(solution, stdout):
    """nincs eset, nincs változat, és amit senki nem fog meg"""
    _eq(solution.folosleges([], BAD), [], "esetek nélkül az érték")
    _eq(solution.folosleges([(1, False)], {}), [(1, False)], "változatok nélkül az érték")
    _eq(solution.folosleges([(1, False)], BAD), [], "egyetlen hasznos esetnél az érték")
