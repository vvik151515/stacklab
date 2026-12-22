"""E1a pb-kicsi: a legkisebb hibát okozó lista."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_example(solution, stdout):
    """a minta: két elem együtt"""
    _eq(solution.legkisebb([5, 8, 3, 9, 1], lambda x: 8 in x and 1 in x), [8, 1], "az érték")


def check_neighbours(solution, stdout):
    """szomszédos elemek és az első elem"""
    _eq(solution.legkisebb([1, 2, 3, 4], lambda x: 1 in x and 4 in x), [1, 4], "az érték")
    _eq(solution.legkisebb([7, 7, 7, 7], lambda x: x.count(7) >= 2), [7, 7], "az érték")
    _eq(solution.legkisebb(["a", "b", "c"], lambda x: "c" in x), ["c"], "az érték")


def check_not_failing(solution, stdout):
    """ha a teljes lista sem hibás"""
    _eq(solution.legkisebb([1, 2], lambda x: 9 in x), None, "az érték")


def check_untouched(solution, stdout):
    """az eredeti lista érintetlen"""
    songs = [5, 8, 3]
    solution.legkisebb(songs, lambda x: 3 in x)
    _eq(songs, [5, 8, 3], "a hívó listájának")
