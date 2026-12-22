"""D2 v-hoseg: a hőségriasztás foka és a tesztje."""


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


def _run(napok, hatar, kell=3):
    best = now = 0
    for fok in napok:
        now = now + 1 if fok >= hatar else 0
        best = max(best, now)
    return best >= kell


def _level(napok, low=25, high=27, kell=3):
    if _run(napok, high, kell):
        return 3
    if _run(napok, low, kell):
        return 2
    return int(any(fok >= low for fok in napok))


def check_function(solution, stdout):
    """a riasztas függvény"""
    rows = [[], [24], [25], [26, 26], [25] * 3, [25, 25, 24, 25], [26] * 5, [27] * 3, [27, 27, 26], [24, 27, 27, 27], [30, 30, 20, 30]]
    rows += [[27, 27, 27, 10], [25, 26, 27], [10, 26, 26, 26, 10], [24.9] * 4, [26.9] * 3, [28, 28, 20, 25, 25, 25]]
    for napok in rows:
        _eq(solution.riasztas(napok), _level(napok), f"riasztas({napok})")


def check_test_accepts(solution, stdout):
    """a teszt a jó változatot átengedi"""
    _judge(solution.teszt, [("a leírás szerinti", _level)], [])


def check_test_catches(solution, stdout):
    """a teszt a kilenc hibás változatot megfogja"""
    bad = [
        ("éppen 25 foknál még nem jelez", lambda n: _level(n, low=25.01)),
        ("24 foknál már jelez", lambda n: _level(n, low=24)),
        ("éppen 27 foknál csak 2. fokot ad", lambda n: _level(n, high=27.01)),
        ("26 foknál már 3. fokot ad", lambda n: _level(n, high=26)),
        ("két egymást követő nap is elég neki", lambda n: _level(n, kell=2)),
        ("négy egymást követő nap kell neki", lambda n: _level(n, kell=4)),
        ("nem nézi, hogy egymás után vannak-e", lambda n: _level(sorted(n))),
        ("a 3. fokot sosem adja meg", lambda n: min(_level(n), 2)),
        ("üres listánál leáll", lambda n: _level(n) if n[0] is not None else 0),
    ]
    _judge(solution.teszt, [], bad)
