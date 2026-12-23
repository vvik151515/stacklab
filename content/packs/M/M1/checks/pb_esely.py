"""M1 pb-esely: az esély és a mögötte álló adat."""


def _eq(solution, folytatasok, szo, want):
    got = solution.leiras(dict(folytatasok), szo)
    assert got == want, f"leiras({folytatasok}, {szo!r}) értéke {want!r} kellene, de {got!r} lett"


def check_share(solution, stdout):
    """ismert folytatás"""
    _eq(solution, {"lefutott": 1, "elindult": 2}, "elindult", "67% (3 esetből 2)")
    _eq(solution, {"jár": 1}, "jár", "100% (1 esetből 1)")
    _eq(solution, {"a": 5, "b": 3, "c": 12}, "b", "15% (20 esetből 3)")


def check_never(solution, stdout):
    """sosem látott folytatás"""
    _eq(solution, {"lefutott": 1, "elindult": 2}, "leállt", "0% (3 esetből 0)")


def check_no_data(solution, stdout):
    """üres szótár"""
    _eq(solution, {}, "leállt", "nincs adat")
