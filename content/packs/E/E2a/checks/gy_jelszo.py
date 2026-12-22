"""E2a gy-jelszo: jelszóellenőrző és a tesztje."""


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


def _strong(jelszo, nev, shortest=12, mixed=True, digit=True, name=2):
    if len(jelszo) < shortest:
        return False
    if mixed and jelszo.isdecimal():
        return False
    if digit and not any(c.isdecimal() for c in jelszo):
        return False
    if name == 2:
        return nev.lower() not in jelszo.lower()
    return name == 0 or nev not in jelszo


def _given(jelszo, nev):
    if len(jelszo) <= 12 or jelszo.isdecimal():
        return False
    return nev not in jelszo


def check_function(solution, stdout):
    """az eros függvény"""
    rows = [("abcdefghijk1", "Anna"), ("abcdefghij1", "Anna"), ("abcdefghijkl", "Anna"), ("123456789012", "Anna")]
    rows += [("abcdef-ghijk-", "Anna"), ("123456-789012", "Anna"), ("zold-hajo-ANNA-77", "Anna"), ("zold-hajo-anna-77", "Anna")]
    rows += [("zold-hajo-Anna-77", "Anna"), ("zold-hajo-ana-77", "Anna"), ("", "Anna"), ("zoldhajo7-bela", "BÉLA"), ("zoldhajo7-béla", "BÉLA")]
    for jelszo, nev in rows:
        _eq(solution.eros(jelszo, nev), _strong(jelszo, nev), f"eros({jelszo!r}, {nev!r})")


def check_test(solution, stdout):
    """a teszt a jót átengedi, a hibásakat megfogja"""
    bad = [
        ("a kapott válasz", _given),
        ("a 12 karakteres jelszót elutasítja", lambda j, n: _strong(j, n, shortest=13)),
        ("a 11 karakteres jelszót is elfogadja", lambda j, n: _strong(j, n, shortest=11)),
        ("a csupa számjegyből állót is elfogadja", lambda j, n: _strong(j, n, mixed=False)),
        ("számjegy nélkül is elfogadja", lambda j, n: _strong(j, n, digit=False)),
        ("a nevet nem vizsgálja", lambda j, n: _strong(j, n, name=0)),
        ("a névnél számít neki a kis- és nagybetű", lambda j, n: _strong(j, n, name=1)),
    ]
    _judge(solution.teszt, [("a leírás szerinti", _strong)], bad)
