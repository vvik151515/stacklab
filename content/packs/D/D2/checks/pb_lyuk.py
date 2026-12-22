"""D2 pb-lyuk: melyik rossz változat csúszik át."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


BAD = {
    "z, mindig páros": lambda n: True,
    "a nulla kimarad": lambda n: n % 2 == 0 and n != 0,
    "fordítva": lambda n: n % 2 == 1,
}


def check_example(solution, stdout):
    """két eset, három változat"""
    _eq(solution.atcsuszik([(2, True), (3, False)], BAD), ["a nulla kimarad"], "az érték")


def check_order(solution, stdout):
    """több átcsúszó, ábécérendben"""
    _eq(solution.atcsuszik([(2, True)], BAD), ["a nulla kimarad", "z, mindig páros"], "egyetlen esettel az érték")


def check_edges(solution, stdout):
    """üres készlet, teljes készlet, nincs változat"""
    _eq(solution.atcsuszik([], BAD), sorted(BAD), "esetek nélkül az érték")
    _eq(solution.atcsuszik([(0, True), (1, False)], BAD), [], "két jó esettel az érték")
    _eq(solution.atcsuszik([(2, True)], {}), [], "változatok nélkül az érték")
