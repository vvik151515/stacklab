"""F7 gy-zona: RFC 3339, full-time, a gy-ido programjára építve."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_old(solution, stdout):
    """az ido_hibak ugyanúgy működik, mint eddig"""
    for text, want in (("10:15:00", []), ("10:15", ["alak"]), ("24:61:00", ["óra", "perc"]), ("10:15:00Z", ["alak"]), ("9:15:00", ["alak"]), ("1a:15:00", ["alak"]), ("10:15:00.", ["alak"])):
        _eq(solution.ido_hibak(text), want, f"ido_hibak({text!r})")


def check_good(solution, stdout):
    """világidő és eltolás"""
    for text in ("10:15:00Z", "10:15:00z", "10:15:00+02:00", "10:15:00.25-03:30", "23:59:60+23:59", "00:00:00-00:00"):
        _eq(solution.teljes_hibak(text), [], f"teljes_hibak({text!r})")


def check_shape(solution, stdout):
    """ami nem felel meg a nyelvtannak"""
    for text in ("10:15:00", "10:15:00 Z", "10:15:00+2:00", "10:15:00+0200", "10:15:00*02:00", "10:15:00ZZ", "10:15Z", "10:15+02:00", "10:15+24:00", "10:15:00+aa:00", "10:15:00+02:00Z", "", "Z", "+02:00"):
        _eq(solution.teljes_hibak(text), ["alak"], f"teljes_hibak({text!r})")


def check_values(solution, stdout):
    """rossz értékek az időben és az eltolásban"""
    for text, want in (
        ("25:15:00Z", ["óra"]),
        ("10:15:00+24:00", ["eltolás"]),
        ("10:15:00-02:60", ["eltolás"]),
        ("10:15:00+24:60", ["eltolás"]),
        ("24:60:61-99:99", ["óra", "perc", "másodperc", "eltolás"]),
    ):
        _eq(solution.teljes_hibak(text), want, f"teljes_hibak({text!r})")
