"""P10 pb-foglalas: egy foglalás összes tartalmi hibája."""

NEV = "nev: hiányzik"
LETSZAM = "letszam: 1 és 8 közötti egész szám kell"
NAP = "nap: nem létező nap"
GOOD = {"nev": "Kiss Anna", "letszam": 4, "nap": "2026-05-04"}


def _case(solution, foglalas, want):
    got = solution.hibak(foglalas)
    assert got == want, f"{foglalas}: {want} kellene, de {got!r} lett"


def check_good(solution, stdout):
    """jó foglalások, a határokon is"""
    for change in ({}, {"letszam": 1}, {"letszam": 8}, {"nap": "2028-02-29"}, {"megjegyzes": "ablaknál"}):
        _case(solution, {**GOOD, **change}, [])


def check_name(solution, stdout):
    """a név"""
    for nev in (None, "", "   "):
        _case(solution, {**GOOD, "nev": nev}, [NEV])
    _case(solution, {"letszam": 2, "nap": "2026-05-04"}, [NEV])


def check_people(solution, stdout):
    """a létszám"""
    for letszam in (0, 9, -3, "4", 4.0, None, True):
        _case(solution, {**GOOD, "letszam": letszam}, [LETSZAM])
    _case(solution, {"nev": "a", "nap": "2026-05-04"}, [LETSZAM])


def check_day(solution, stdout):
    """a nap"""
    for nap in ("2026-02-30", "2027-02-29", "holnap", "", None, "2026.05.04"):
        _case(solution, {**GOOD, "nap": nap}, [NAP])
    _case(solution, {"nev": "a", "letszam": 2}, [NAP])


def check_together(solution, stdout):
    """több hiba egyszerre, a leírás sorrendjében"""
    _case(solution, {}, [NEV, LETSZAM, NAP])
    _case(solution, {"nev": "Béla", "letszam": 12, "nap": "tegnap"}, [LETSZAM, NAP])
