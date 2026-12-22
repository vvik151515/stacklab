"""D2 pb-monogram: teszt a bejelentett hibára, aztán javítás."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def _passes(teszt, f):
    """Igaz, ha a tanuló tesztje hiba nélkül lefut a kapott függvényen."""
    try:
        teszt(f)
    except Exception:
        return False
    return True


def _judge(teszt, good, bad):
    for name, f in good:
        assert _passes(teszt, f), f"a teszt a jó függvényt is megbuktatja ({name}); ellenőrizd a várt értékeket a leírásból"
    missed = [name for name, f in bad if _passes(teszt, f)]
    assert not missed, f"a teszt {len(missed)} hibás változatot átenged; az egyik: {missed[0]}"


def _good(nev):
    return "".join(resz[0] for resz in nev.split())


def check_fixed(solution, stdout):
    """a javított monogram"""
    for nev, want in [("Kiss Anna", "KA"), ("Nagy  Béla", "NB"), ("Kovács Éva Mária", "KÉM"), (" Tóth   Ede ", "TE")]:
        _eq(solution.monogram(nev), want, f"monogram({nev!r})")


def check_test_accepts(solution, stdout):
    """a teszt a jó változatot átengedi"""
    _judge(solution.teszt, [("bármennyi szóközt elfogad", _good)], [])


def check_test_reported(solution, stdout):
    """a teszt a bejelentett hibán elbukik"""
    old = ("az eredeti, amely két szóköznél leáll", lambda nev: "".join(resz[0] for resz in nev.split(" ")))
    _judge(solution.teszt, [], [old])


def check_test_keeps(solution, stdout):
    """a teszt azt is őrzi, ami eddig jó volt"""
    bad = [
        ("csak az első és az utolsó tagot nézi", lambda nev: nev.split()[0][0] + nev.split()[-1][0]),
        ("csak az első tagot nézi", lambda nev: nev[0]),
    ]
    _judge(solution.teszt, [], bad)
