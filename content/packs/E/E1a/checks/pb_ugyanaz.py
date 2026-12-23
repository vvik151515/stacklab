"""E1a pb-ugyanaz: egyformának látszó nevek."""

from unicodedata import normalize


def _forms(nev):
    return [normalize("NFC", nev), normalize("NFD", nev)]


def _books(solution, nev, sorok):
    return list(solution.konyvei(nev, list(sorok)))


def check_reported(solution, stdout):
    """a bejelentett eset: Rékánál két könyv van"""
    egy, ketto = _forms("Kiss Réka")
    got = _books(solution, egy, [f"{ketto};Rumini", f"{ketto};Momo"])
    assert got == ["Rumini", "Momo"], (
        f"a listában külön ékezettel áll a név: ['Rumini', 'Momo'] kellene, de {got!r} lett"
    )


def check_either_side(solution, stdout):
    """a másféle írás bármelyik oldalon előfordulhat"""
    for keresett in _forms("Nagy Györgyi"):
        for olvaso in _forms("Nagy Györgyi"):
            got = _books(solution, keresett, [f"{olvaso};Dűne"])
            hol = f"a keresett név {len(keresett)}, a listában lévő {len(olvaso)} karakterből áll"
            assert got == ["Dűne"], f"{hol}: ['Dűne'] kellene, de {got!r} lett"


def check_still_different(solution, stdout):
    """ami valóban más név, az más is marad"""
    sorok = ["Kiss Réka;Rumini", "Kiss Reka;Momo", "Kiss Rékáné;Dűne", "kiss réka;Vuk"]
    for nev, want in (("Kiss Réka", ["Rumini"]), ("Kiss Reka", ["Momo"]), ("Nagy Réka", [])):
        got = _books(solution, nev, sorok)
        assert got == want, (
            f"konyvei({nev!r}, …) értéke {want!r} kellene, de {got!r} lett: a hasonló nevek külön olvasók"
        )
