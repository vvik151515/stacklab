"""D2 gy-szallitas: gyenge és téves teszt javítása."""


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


def _fee(osszeg, torzs, free=10000, member=5000):
    return 0 if osszeg == 0 or osszeg >= (member if torzs else free) else 1490


def check_function(solution, stdout):
    """a dij függvény változatlanul jó"""
    for osszeg in [0, 1, 4999, 5000, 9999, 10000, 20000]:
        for torzs in [False, True]:
            _eq(solution.dij(osszeg, torzs), _fee(osszeg, torzs), f"dij({osszeg}, {torzs})")


def check_test_accepts(solution, stdout):
    """a teszt a jó változatot átengedi"""
    _judge(solution.teszt, [("a leírás szerinti", _fee)], [])


def check_test_catches(solution, stdout):
    """a teszt a hibás változatokat megfogja"""
    bad = [
        ("10 000 forintnál még fizetni kell", lambda o, t: 1490 if o == 10000 and not t else _fee(o, t)),
        ("9999 forintnál már ingyenes", lambda o, t: 0 if o == 9999 else _fee(o, t)),
        ("a törzsvásárló 5000 forintnál még fizet", lambda o, t: 1490 if o == 5000 else _fee(o, t)),
        ("a törzsvásárló 4999 forintnál már nem fizet", lambda o, t: 0 if o == 4999 and t else _fee(o, t)),
        ("mindenkinek 5000 forinttól ingyenes", lambda o, t: _fee(o, True)),
        ("a törzsvásárlónak nincs kedvezménye", lambda o, t: _fee(o, False)),
        ("az üres kosárra is van díj", lambda o, t: 1490 if o == 0 else _fee(o, t)),
        ("a törzsvásárlónak mindig ingyenes", lambda o, t: 0 if t else _fee(o, t)),
    ]
    _judge(solution.teszt, [], bad)


def check_message(solution, stdout):
    """az üzenetből kiderül, melyik eset bukott el, és mi lett az eredmény"""
    try:
        solution.teszt(lambda osszeg, torzs: 777)
    except AssertionError as exc:
        assert "777" in str(exc), f"az üzenetben nincs benne a kapott érték; ez áll benne: {str(exc)!r}"
        assert any(ch.isdecimal() for ch in str(exc).replace("777", "")), "az üzenetből nem derül ki, melyik eset bukott el"
