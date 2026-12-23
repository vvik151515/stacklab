"""D2 pb-honap: a napok(honap) függvény tesztje."""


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


def _days(honap):
    return [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][honap - 1]


def check_good(solution, stdout):
    """a jó függvényt átengedi"""
    assert _passes(solution.teszt, _days), "a teszt a jó függvényt is megbuktatja; nézd át a várt értékeket"


def check_simple(solution, stdout):
    """megfogja, ha minden hónap egyforma"""
    _judge(solution.teszt, [], [("minden hónap 31 napos", lambda h: 31), ("minden hónap 30 napos", lambda h: 30)])


def check_february(solution, stdout):
    """megfogja a rossz februárt"""
    bad = [("a február 30 napos", lambda h: 30 if h == 2 else _days(h)), ("a február 29 napos", lambda h: 29 if h == 2 else _days(h))]
    _judge(solution.teszt, [], bad)


def check_groups(solution, stdout):
    """megfogja, ha csak az egyik csoport rossz"""
    bad = [
        ("minden 30 napos hónapra 31-et ad, a többi jó", lambda h: 31 if _days(h) == 30 else _days(h)),
        ("minden 31 napos hónapra 30-at ad, a többi jó", lambda h: 30 if _days(h) == 31 else _days(h)),
    ]
    _judge(solution.teszt, [], bad)


def check_alternating(solution, stdout):
    """megfogja a 31-30-31 váltakozást"""
    _judge(solution.teszt, [], [("a páratlan hónapok 31, a párosak 30 naposak", lambda h: 28 if h == 2 else 31 if h % 2 else 30)])
