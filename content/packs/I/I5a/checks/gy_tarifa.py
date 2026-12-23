"""I5a gy-tarifa: a módosító levél, a gy-parkolo programjára építve."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"
    assert not isinstance(got, float), f"{call}: egész forint kell, de {got!r} lett; az egész osztás jele a //"


def _all(solution, rows, *more):
    for minutes, want in rows:
        _eq(solution.dij(minutes, *more), want, f"dij{(minutes, *more)}")


def check_weekday(solution, stdout):
    """hétköznap: 30 ingyenes perc, a legnagyobb díj 4800"""
    _all(solution, ((0, 0), (30, 0), (31, 600), (90, 600), (91, 1200), (450, 4200), (451, 4800), (3000, 4800)))
    _all(solution, ((30, 0), (31, 600)), False, False)


def check_weekend(solution, stdout):
    """hétvégén: 60 ingyenes perc, a legnagyobb díj marad 4200"""
    _all(
        solution,
        ((31, 0), (60, 0), (61, 600), (120, 600), (121, 1200), (480, 4200), (481, 4200), (3000, 4200)),
        False,
        True,
    )


def check_electric(solution, stdout):
    """az elektromos autó 6 óra után is fél árat fizet"""
    _all(solution, ((30, 0), (31, 300), (360, 1800), (361, 1800), (3000, 2400)), True)
    _all(solution, ((60, 0), (61, 300), (3000, 2100)), True, True)
