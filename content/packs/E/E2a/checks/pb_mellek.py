"""E2a pb-mellek: megváltozott-e a kapott lista."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_example(solution, stdout):
    """a minta: sort igen, sorted nem"""
    _eq(solution.modosit(lambda l: l.sort(), [3, 1, 2]), True, "a sort hívására az érték")
    _eq(solution.modosit(sorted, [3, 1, 2]), False, "a sorted hívására az érték")


def check_kinds(solution, stdout):
    """hozzáfűzés, törlés, csere"""
    _eq(solution.modosit(lambda l: l.append(0), [1]), True, "az append hívására az érték")
    _eq(solution.modosit(lambda l: l.pop(), [1, 1]), True, "a pop hívására az érték")
    _eq(solution.modosit(lambda l: l.reverse(), [1, 2]), True, "a reverse hívására az érték")
    _eq(solution.modosit(lambda l: l + [1], [1, 2]), False, "az l + [1] kifejezésre az érték")


def check_caller(solution, stdout):
    """a hívó listája érintetlen"""
    mine = [3, 1, 2]
    solution.modosit(lambda l: l.sort(), mine)
    _eq(mine, [3, 1, 2], "a hívó listájának")
