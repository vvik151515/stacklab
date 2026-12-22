"""D2 gy-rekesz: függvény és teszt a csomagautomatához."""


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


def _box(cm):
    return None if cm <= 0 or cm > 40 else "S" if cm <= 10 else "M" if cm <= 20 else "L"


def check_function(solution, stdout):
    """a rekesz függvény, minden csoportban és határon"""
    for cm in [-5, -1, 0, 1, 5, 9, 10, 11, 15, 19, 20, 21, 30, 39, 40, 41, 100]:
        _eq(solution.rekesz(cm), _box(cm), f"rekesz({cm})")


def check_test_accepts(solution, stdout):
    """a teszt a jó változatot átengedi"""
    _judge(solution.teszt, [("a leírás szerinti", _box)], [])


def check_test_catches(solution, stdout):
    """a teszt a nyolc hibás változatot megfogja"""
    bad = [
        ("a 10 cm-es csomag már M", lambda c: "M" if c == 10 else _box(c)),
        ("a 11 cm-es csomag még S", lambda c: "S" if c == 11 else _box(c)),
        ("a 20 cm-es csomag már L", lambda c: "L" if c == 20 else _box(c)),
        ("a 21 cm-es csomag még M", lambda c: "M" if c == 21 else _box(c)),
        ("a 40 cm-es csomag nem fér be", lambda c: None if c == 40 else _box(c)),
        ("a 41 cm-es csomag befér", lambda c: "L" if c == 41 else _box(c)),
        ("a nulla magasság S", lambda c: "S" if c == 0 else _box(c)),
        ("az 1 cm-es csomagra None", lambda c: None if c == 1 else _box(c)),
    ]
    _judge(solution.teszt, [], bad)
