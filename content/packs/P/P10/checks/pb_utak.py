"""P10 pb-utak: négy érték útja egy rendelésben."""

# ruff: noqa: F821 - the check runner provides run_with

OTHER = {
    "szam": 7,
    "vevo": {"nev": "X", "cim": {"varos": "Pécs", "utca": "Y u. 1."}},
    "tetelek": [{"nev": "tű", "db": 3, "ar": 50, "szinek": ["ezüst"]}, {"nev": "cérna", "db": 9, "ar": 11, "szinek": ["piros", "fehér"]}],
}


def _value(name, first, second, why):
    got = run_with()[0].get(name)
    assert got == first, f"{name}: {first!r} kellene, de {got!r} lett; {why}"
    got = run_with({"rendeles": OTHER})[0].get(name)
    assert got == second, f"{name}: egy másik rendelésnél {second!r} kellene, de {got!r} lett; az utat írd le, ne az értéket"


def check_city(solution, stdout):
    """a vevő városa"""
    _value("varos", "Szeged", "Pécs", "három lépés: vevő, cím, város")


def check_name(solution, stdout):
    """a második tétel neve"""
    _value("masodik_nev", "bögre", "cérna", "a tételek listája nullától számoz")


def check_colour(solution, stdout):
    """a második tétel első színe"""
    _value("bogre_elso_szine", "kék", "piros", "a szinek is lista")


def check_price(solution, stdout):
    """az első tétel összesen"""
    _value("elso_ara", 7200, 150, "darab szorozva árral, mindkettő az első tételből")
