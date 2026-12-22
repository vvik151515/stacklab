"""E2a v-meroora: a vízóra fogyasztása és a tesztje."""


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


def _use(allasok, size=10000):
    return [(b - a) % size for a, b in zip(allasok, allasok[1:])]


def _given(allasok):
    out = []
    while len(allasok) > 1:
        before = allasok.pop(0)
        out.append(abs(allasok[0] - before))
    return out


def _emptying(allasok):
    out = _use(allasok)
    allasok.clear()
    return out


def check_function(solution, stdout):
    """a fogyasztas függvény"""
    rows = [[], [5], [120, 135, 151], [7, 7], [9990, 10], [9999, 0], [0, 9999], [5000, 4999], [9000, 200, 200, 9100, 50]]
    for allasok in rows:
        _eq(solution.fogyasztas(list(allasok)), _use(allasok), f"fogyasztas({allasok})")


def check_untouched(solution, stdout):
    """a kapott lista nem változik"""
    allasok = [120, 135, 9]
    solution.fogyasztas(allasok)
    _eq(allasok, [120, 135, 9], "a hívó listájának")


def check_test(solution, stdout):
    """a teszt a jót átengedi, a hat hibásat megfogja"""
    bad = [
        ("a kapott válasz", _given),
        ("átforduláskor negatív", lambda a: [y - x for x, y in zip(a, a[1:])]),
        ("átforduláskor 9999-cel számol", lambda a: [y - x if y >= x else y - x + 9999 for x, y in zip(a, a[1:])]),
        ("az azonos állást teljes körnek veszi", lambda a: [y - x if y > x else y - x + 10000 for x, y in zip(a, a[1:])]),
        ("kiüríti a kapott listát", _emptying),
        ("egyetlen állásnál magát az állást adja", lambda a: _use(a) if len(a) != 1 else list(a)),
    ]
    _judge(solution.teszt, [("a leírás szerinti", _use)], bad)
