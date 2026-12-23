"""E1a pb-felez: az első rossz oldal kevés próbával."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def _search(solution, last, first_bad):
    calls = []

    def bad(page):
        assert 1 <= page <= last, f"nincs {page}. oldal"
        calls.append(page)
        return page >= first_bad

    return solution.elcsuszas(last, bad), len(calls)


def check_result(solution, stdout):
    """jó oldalt ad, a széleken is"""
    for last, first_bad in [(1000, 618), (1000, 2), (1000, 1000), (2, 2), (3, 2), (3, 3), (17, 9)]:
        got, _ = _search(solution, last, first_bad)
        _eq(got, first_bad, f"{last} oldalnál, ha az első rossz oldal száma {first_bad}: az érték")


def check_few_calls(solution, stdout):
    """ezer oldalnál legfeljebb tíz megnézés"""
    for first_bad in [2, 500, 501, 618, 999, 1000]:
        _, calls = _search(solution, 1000, first_bad)
        assert calls <= 10, f"{calls} oldalt nézett meg; felezéssel tíz elég"
