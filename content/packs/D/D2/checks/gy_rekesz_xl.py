"""D2 gy-rekesz-xl: a csomagautomata új szabálya, tesztje és a régi program."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def _passes(teszt, f):
    """Igaz, ha a tanuló tesztje hiba nélkül lefut a kapott függvényen."""
    try:
        teszt(f)
    except Exception:
        return False
    return True


def _box(cm):
    if cm <= 0:
        return "hibás adat"
    return "S" if cm <= 10 else "M" if cm <= 20 else "L" if cm <= 40 else "XL" if cm <= 60 else None


def _old(cm):
    return None if cm <= 0 or cm > 40 else _box(cm)


def check_function(solution, stdout):
    """a rekesz függvény az új szabály szerint"""
    for cm in [-5, -1, 0, 1, 5, 10, 11, 20, 21, 39, 40, 41, 50, 59, 60, 61, 100]:
        _eq(solution.rekesz(cm), _box(cm), f"rekesz({cm})")


def check_test_accepts(solution, stdout):
    """az új teszt a jó programot átengedi"""
    assert _passes(solution.teszt, _box), (
        "a teszt a jó függvényt is megbuktatja; ellenőrizd a várt értékeket az új leírásból"
    )


def check_test_old(solution, stdout):
    """az új teszt a régi programot megfogja"""
    assert not _passes(solution.teszt, _old), (
        "a teszt a régi programot is jónak tartja, tehát az új szabályról nem kérdez semmit"
    )


def check_test_catches(solution, stdout):
    """az új teszt a félig átírt programokat is megfogja"""
    bad = [
        ("a 41 cm-es csomag nem fér be", lambda c: None if c == 41 else _box(c)),
        ("a 40 cm-es csomag már XL", lambda c: "XL" if c == 40 else _box(c)),
        ("a 60 cm-es csomag nem fér be", lambda c: None if c == 60 else _box(c)),
        ("a 61 cm-es csomag befér", lambda c: "XL" if c == 61 else _box(c)),
        ("nullára None a válasz", lambda c: None if c == 0 else _box(c)),
        ("negatív magasságra None a válasz", lambda c: None if c < 0 else _box(c)),
        ("a 10 cm-es csomag már M", lambda c: "M" if c == 10 else _box(c)),
        ("a 21 cm-es csomag még M", lambda c: "M" if c == 21 else _box(c)),
    ]
    missed = [name for name, f in bad if _passes(solution.teszt, f)]
    assert not missed, f"a teszt {len(missed)} hibás változatot átenged; az egyik: {missed[0]}"
