"""E2a gy-kereso: ellenpélda-kereső listás feladatokhoz."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_example(solution, stdout):
    """eltérések száma és a legrövidebb"""
    inputs = [[1, 2, 3], [5, 5, 1], [4, 4], [7, 7], [2]]
    got = solution.keres(lambda x: len(set(x)), len, lambda i: inputs[i], 5)
    _eq(got, (3, [4, 4]), "az érték")


def check_none(solution, stdout):
    """nincs eltérés"""
    _eq(solution.keres(sorted, sorted, lambda i: [i, 1], 4), (0, None), "az érték")
    _eq(solution.keres(max, min, lambda i: [i], 0), (0, None), "nulla próbánál az érték")


def check_empty(solution, stdout):
    """az üres lista is ellenpélda"""
    inputs = [[1], [], [2, 3]]
    _eq(solution.keres(lambda x: 0, lambda x: 1, lambda i: inputs[i], 3), (3, []), "az érték")


def check_side_effect(solution, stdout):
    """a kapott függvény módosíthatja a listáját"""

    def greedy(x):
        x.sort()
        return x.pop() if x else 0

    inputs = [[3, 1], [2, 9, 4], [5, 8]]
    _eq(solution.keres(greedy, lambda x: x[0], lambda i: inputs[i], 3), (2, [5, 8]), "az érték")
