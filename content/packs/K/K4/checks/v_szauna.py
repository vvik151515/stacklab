"""K4 v-szauna: félórák, bérlet és a tesztjük."""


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


def _dij(perc, berletes=False):
    halves = (perc + 29) // 30
    return (max(halves - 1, 0) if berletes else halves) * 900


def _given(perc, berletes=False):
    return (perc // 30 + (0 if berletes else 1)) * 900


def check_function(solution, stdout):
    """a dij függvény, a régi hívásokkal"""
    for perc in [0, 1, 29, 30, 31, 59, 60, 61, 90, 91, 240]:
        _eq(solution.dij(perc), _dij(perc), f"dij({perc})")
        _eq(solution.dij(perc, berletes=True), _dij(perc, True), f"dij({perc}, berletes=True)")
        _eq(solution.dij(perc, berletes=False), _dij(perc), f"dij({perc}, berletes=False)")


def check_test(solution, stdout):
    """a teszt a jót átengedi, a hat hibásat megfogja"""
    bad = [
        ("a régi számolás", _given),
        ("a bérletet figyelmen kívül hagyja", lambda p, berletes=False: _dij(p)),
        ("bérlettel minden ingyen van", lambda p, berletes=False: 0 if berletes else _dij(p)),
        ("nulla percnél bérlettel negatív", lambda p, berletes=False: _dij(p) - 900 * berletes),
        ("a megkezdett félórát nem számolja", lambda p, berletes=False: max(p // 30 - berletes, 0) * 900),
        ("nulla percért is kér pénzt", lambda p, berletes=False: _dij(max(p, 1), berletes)),
    ]
    _judge(solution.teszt, [("a leírás szerinti", _dij)], bad)
