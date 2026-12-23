"""P6 pb-arak: szűrés és átalakítás."""


def check_filter(solution, stdout):
    """olcsok: a határ még belefér"""
    for arak, hatar, want in (([620, 1200, 380, 990], 990, [620, 380, 990]), ([5, 6, 7], 4, []), ([], 100, [])):
        got = solution.olcsok(arak, hatar)
        assert got == want, f"olcsok({arak}, {hatar}) értéke {want} kellene, de {got!r} lett"


def check_raise(solution, stdout):
    """emelt: minden ár nő"""
    for arak, forint, want in (([620, 380], 50, [670, 430]), ([100, 100], -10, [90, 90]), ([], 50, [])):
        got = solution.emelt(arak, forint)
        assert got == want, f"emelt({arak}, {forint}) értéke {want} kellene, de {got!r} lett"


def check_untouched(solution, stdout):
    """a kapott lista nem változik"""
    data = [620, 1200, 380]
    solution.olcsok(data, 500)
    solution.emelt(data, 50)
    assert data == [620, 1200, 380], f"a hívó listája megváltozott: {data}"
