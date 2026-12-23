"""P6 gy-egyesit: akárhány lista neveiből egy, ismétlődés nélkül."""


def _expect(solution, want, *lists):
    copies = [list(one) for one in lists]
    got = solution.egyesit(*lists)
    shown = ", ".join(repr(one) for one in copies)
    assert got == want, f"egyesit({shown}) értéke {want!r} kellene, de {got!r} lett"
    assert [list(one) for one in lists] == copies, "a függvény megváltoztatta az egyik kapott listát"


def check_two(solution, stdout):
    """két lista, egy közös névvel"""
    _expect(solution, ["web01", "db01", "log01"], ["web01", "db01"], ["db01", "log01"])


def check_any_number(solution, stdout):
    """egy, három és nulla lista"""
    _expect(solution, ["b", "a"], ["b", "a"])
    _expect(solution, ["c", "a", "b", "d"], ["c"], ["a", "b"], ["b", "c", "d"])
    _expect(solution, [])


def check_repeated(solution, stdout):
    """egy listán belüli ismétlődés és üres lista"""
    _expect(solution, ["x", "y"], ["x", "x", "y"], [], ["y"])


def check_new_list(solution, stdout):
    """az eredmény új lista: a bővítése nem érinti a hívóét"""
    own = ["web01"]
    got = solution.egyesit(own)
    got.append("proba")
    assert own == ["web01"], "az eredmény ugyanaz a lista, mint a kapott első: a bővítése a hívóét is megváltoztatja"
