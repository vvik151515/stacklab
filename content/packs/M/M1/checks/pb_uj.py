"""M1 pb-uj: van-e forrása az állításnak?"""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"

LOG = ["A mentés hibával leállt.", "A webszerver elindult.", " Az adatbázis lassú. "]


def check_known(solution, stdout):
    """igazolt: betűméret és szélső szóköz nem számít"""
    for text in ("A webszerver elindult.", "a webszerver elindult. ", "AZ ADATBÁZIS LASSÚ.", " A mentés hibával leállt."):
        _eq(solution.allapot(LOG, text), "igazolt", f"allapot(napló, {text!r})")


def check_unknown(solution, stdout):
    """nincs rá forrás: a részlet és az összerakott mondat sem elég"""
    for text in ("A mentés elindult.", "A webszerver", "A webszerver elindult. A mentés hibával leállt.", ""):
        _eq(solution.allapot(LOG, text), "nincs rá forrás", f"allapot(napló, {text!r})")
    _eq(solution.allapot([], "A mentés elindult."), "nincs rá forrás", "üres naplóval")
