"""I5a v-kolcsonzo: kerékpárkölcsönző angol szabályzata."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"
    assert not isinstance(got, float), f"{call}: egész forint kell, de {got!r} lett; az egész osztás jele a //"


def _all(solution, rows):
    for args, want in rows:
        _eq(solution.osszeg(*args), want, f"osszeg{args}")


def check_price(solution, stdout):
    """alapár és a négyórás kedvezmény"""
    _all(solution, (((1, 1), 900), ((3, 2), 5400), ((4, 1), 2880), ((5, 2), 7200), ((0, 3), 0)))


def check_members(solution, stdout):
    """tagok: 1000 Ft levonás, kivéve 5000 alatt"""
    _all(solution, (((3, 2, True), 4400), ((2, 2, True), 3600), ((5, 2, True), 6200), ((7, 1, True), 4040), ((0, 3, True), 0)))


def check_after_discount(solution, stdout):
    """az 5000 forintos határ a kedvezmény utáni árra vonatkozik"""
    _all(solution, (((6, 1, True), 4320), ((6, 1), 4320)))


def check_count(solution, stdout):
    """legfeljebb hat, legalább egy kerékpár"""
    _all(solution, (((1, 6), 5400), ((1, 7), None), ((1, 0), None), ((1, 1, True), 900)))
