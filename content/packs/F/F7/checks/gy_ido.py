"""F7 gy-ido: RFC 3339, partial-time."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_good(solution, stdout):
    """ami megfelel a szabványnak"""
    for text in ("00:00:00", "23:59:60", "10:15:00.5", "10:15:00.123456"):
        _eq(solution.ido_hibak(text), [], f"ido_hibak({text!r})")


def check_shape(solution, stdout):
    """az alak hibái, a határeseteknél is"""
    for text in ("10:15", "9:15:00", "10:15:00:00", "10-15-00", "10:15:00.", "10:15:00.5s", "10:-1:00", "+1:00:00", "", "010:15:00"):
        _eq(solution.ido_hibak(text), ["alak"], f"ido_hibak({text!r})")


def check_values(solution, stdout):
    """a rossz értékek neve, sorrendben"""
    for text, want in (("24:00:00", ["óra"]), ("23:60:00", ["perc"]), ("23:59:61", ["másodperc"]), ("99:99:99.9", ["óra", "perc", "másodperc"])):
        _eq(solution.ido_hibak(text), want, f"ido_hibak({text!r})")


def check_shape_first(solution, stdout):
    """rossz alaknál nem nézi az értékeket"""
    _eq(solution.ido_hibak("99:99"), ["alak"], "ido_hibak('99:99')")
