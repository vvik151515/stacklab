"""F7 pb-azota: melyik változattól létezik?"""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


SINCE = {"a": (3, 9), "b": (2, 7), "c": (3, 12), "d": (3, 10)}


def check_missing(solution, stdout):
    """ami később jelent meg, az hiányzik"""
    _eq(solution.hianyzik(SINCE, (3, 9)), ["c", "d"], "hianyzik(…, (3, 9))")
    _eq(solution.hianyzik(SINCE, (3, 10)), ["c"], "hianyzik(…, (3, 10))")


def check_ends(solution, stdout):
    """mind megvan, vagy egyik sincs"""
    _eq(solution.hianyzik(SINCE, (3, 12)), [], "hianyzik(…, (3, 12))")
    _eq(solution.hianyzik(SINCE, (2, 0)), ["a", "b", "c", "d"], "hianyzik(…, (2, 0))")
