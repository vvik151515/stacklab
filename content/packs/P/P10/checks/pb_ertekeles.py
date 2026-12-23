"""P10 pb-ertekeles: az első vélemény, ha van."""

NONE = "(nincs vélemény)"


def _case(solution, film, want):
    got = solution.elso_velemeny(film)
    assert got == want, f"{film}: {want!r} kellene, de {got!r} lett"


def check_there(solution, stdout):
    """van vélemény"""
    _case(solution, {"cim": "a", "velemenyek": [{"szoveg": "jó", "pont": 9}]}, "jó")
    _case(solution, {"cim": "a", "velemenyek": [{"szoveg": "első", "pont": 1}, {"szoveg": "második", "pont": 9}]}, "első")


def check_missing(solution, stdout):
    """hiányzik, null, üres lista"""
    for film in ({"cim": "a"}, {"cim": "a", "velemenyek": None}, {"cim": "a", "velemenyek": []}):
        _case(solution, film, NONE)


def check_bad_record(solution, stdout):
    """a hibás véleményt nem takarja el"""
    try:
        got = solution.elso_velemeny({"cim": "a", "velemenyek": [{"pont": 5}]})
    except KeyError:
        return
    assert got != NONE, "itt van vélemény, csak a szövege hiányzik; ez hibás rekord, és ezt nem jó „nincs vélemény” üzenettel eltakarni"


def check_printed(solution, stdout):
    """mind a négy film megjelenik"""
    want = ["Csillagpor: Kétszer is megnéztem.", f"Hosszú út: {NONE}", f"Néma tó: {NONE}", f"Kék óra: {NONE}"]
    got = [line.strip() for line in stdout.splitlines() if line.strip()]
    assert got == want, f"{want} kellene, ez jelent meg: {got}"
