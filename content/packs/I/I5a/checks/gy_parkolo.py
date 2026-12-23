"""I5a gy-parkolo: parkolási díj angol szabályzatból."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"
    assert not isinstance(got, float), f"{call}: egész forint kell, de {got!r} lett; az egész osztás jele a //"


def _all(solution, rows, electric):
    for minutes, want in rows:
        _eq(solution.dij(minutes, electric), want, f"dij({minutes}, {electric})")


def check_free(solution, stdout):
    """az első 30 perc ingyenes"""
    _all(solution, ((0, 0), (1, 0), (30, 0)), False)


def check_started_hours(solution, stdout):
    """minden megkezdett óra, az ingyenes rész nélkül"""
    _all(solution, ((31, 600), (90, 600), (91, 1200), (150, 1200), (151, 1800)), False)


def check_limit(solution, stdout):
    """legfeljebb 4200 Ft"""
    _all(solution, ((390, 3600), (391, 4200), (450, 4200), (451, 4200), (3000, 4200)), False)


def check_electric(solution, stdout):
    """fél ár, kivéve 6 óránál hosszabb parkolásnál"""
    _all(solution, ((20, 0), (31, 300), (360, 1800), (361, 3600), (600, 4200)), True)
