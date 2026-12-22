"""K4 pb-idokoz: a napi díj egy helyen."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_same(solution, stdout):
    """kívülről semmi nem változott"""
    for napok in [0, 1, 3, 7, 30]:
        _eq(solution.dij(napok), napok * 400, f"dij({napok})")
        _eq(solution.ajanlat(napok), f"{napok} nap: {napok * 400} Ft", f"ajanlat({napok})")


def check_napidij(solution, stdout):
    """a napidij most mindig 400"""
    assert hasattr(solution, "napidij"), "nincs napidij nevű függvény"
    for napok in [1, 7, 30]:
        _eq(solution.napidij(napok), 400, f"napidij({napok})")


def check_one_place(solution, stdout):
    """mindkét függvény a napidij függvényt kérdezi"""
    mine = solution.napidij
    solution.napidij = lambda napok: 1000 - napok
    got = solution.dij(3), solution.ajanlat(3)
    solution.napidij = mine
    assert got[0] == 3 * 997, "ha a napidij(napok) megváltozik, a dij nem követi"
    assert got[1] == "3 nap: 2991 Ft", "ha a napidij(napok) megváltozik, az ajanlat nem követi"
