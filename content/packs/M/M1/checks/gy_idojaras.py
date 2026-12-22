"""M1 gy-idojaras: szomszédos napok, esély, várható idő."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"

DAYS = ["napos", "napos", "esős", "esős", "napos", "esős", "felhős", "napos", "napos", "esős", "esős"]
MODEL = {"esős": {"napos": 1, "esős": 2, "felhős": 1}, "napos": {"napos": 9, "esős": 1}, "köd": {"esős": 5, "köd": 5}}


def check_counts(solution, stdout):
    """tanit: a szomszédos párok darabszáma"""
    want = {"napos": {"napos": 2, "esős": 3}, "esős": {"esős": 2, "napos": 1, "felhős": 1}, "felhős": {"napos": 1}}
    _eq(solution.tanit(DAYS), want, "tanit(napok)")


def check_short(solution, stdout):
    """tanit: egyetlen napból és üres listából nincs pár"""
    _eq(solution.tanit(["napos"]), {}, "tanit(['napos'])")
    _eq(solution.tanit([]), {}, "tanit([])")


def check_chance(solution, stdout):
    """esely: a mai nap folytatásaihoz mérve"""
    for today, tomorrow, want in (("esős", "esős", 0.5), ("esős", "napos", 0.25), ("napos", "napos", 0.9), ("napos", "köd", 0), ("hó", "napos", 0)):
        got = solution.esely(MODEL, today, tomorrow)
        assert abs(got - want) < 1e-9, f"esely(modell, {today!r}, {tomorrow!r}) értéke {want} kellene, de {got!r} lett"


def check_expected(solution, stdout):
    """varhato: a határ is számít, a legesélyesebb elöl"""
    for today, limit, want in (
        ("esős", 0.25, ["esős", "napos", "felhős"]),
        ("esős", 0.26, ["esős"]),
        ("napos", 0.1, ["napos", "esős"]),
        ("napos", 0.95, []),
        ("köd", 0.5, ["esős", "köd"]),
        ("hó", 0.1, []),
    ):
        _eq(solution.varhato(MODEL, today, limit), want, f"varhato(modell, {today!r}, {limit})")
