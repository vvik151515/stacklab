"""P5 gy-lemezsor: egy lemez állapotsora két függvénnyel."""


def _function(solution, name):
    f = getattr(solution, name, None)
    assert callable(f), f"nem találom a {name} függvényt: a neve pontosan ez legyen"
    return f


def check_percent(solution, stdout):
    """foglaltsag: 365 az 500-ból 73, 0 az 500-ból 0"""
    f = _function(solution, "foglaltsag")
    for used, size, want in ((365, 500, 73.0), (0, 500, 0.0), (1, 8, 12.5), (500, 500, 100.0)):
        got = f(used, size)
        assert got is not None, f"a foglaltsag({used}, {size}) None-t adott vissza: hiányzik a return?"
        assert abs(got - want) < 1e-9, f"a foglaltsag({used}, {size}) értéke {want} kellene, de {got!r} lett"


def check_no_size(solution, stdout):
    """foglaltsag: 0 méretnél None"""
    try:
        got = _function(solution, "foglaltsag")(0, 0)
    except ZeroDivisionError:
        raise AssertionError("0 méretnél nullával osztasz: ezt az osztás előtt kell kiszűrni") from None
    assert got is None, f"a foglaltsag(0, 0) értéke None kellene, de {got!r} lett"


def check_lines(solution, stdout):
    """lemezsor: sima sor, riasztás a küszöbtől, nincs adat"""
    f = _function(solution, "lemezsor")
    cases = (
        (("/", 365, 500), "/: 73.0%"),
        (("/var", 95, 100), "/var: 95.0% RIASZTÁS"),
        (("/home", 90, 100), "/home: 90.0% RIASZTÁS"),
        (("/tmp", 899, 1000), "/tmp: 89.9%"),
        (("/mnt/usb", 0, 0), "/mnt/usb: nincs adat"),
    )
    for args, want in cases:
        got = f(*args)
        assert got is not None, f"a lemezsor{args} None-t adott vissza: a szöveget return-nel kell visszaadni"
        assert got == want, f"a lemezsor{args} értéke {want!r} kellene, de {got!r} lett"


def check_empty_disk(solution, stdout):
    """az üres lemez 0.0%, nem hiányzó adat"""
    got = _function(solution, "lemezsor")("/uj", 0, 500)
    assert got == "/uj: 0.0%", (
        f"a 0%-os foglaltság érvényes adat, '/uj: 0.0%' kellene, de {got!r} lett: is None vizsgálattal különböztesd meg"
    )


def check_threshold(solution, stdout):
    """a kuszob paraméter számít"""
    f = _function(solution, "lemezsor")
    assert f("/", 73, 100, 70) == "/: 73.0% RIASZTÁS", (
        f"70-es küszöbnél a 73% riaszt, de ez jött: {f('/', 73, 100, 70)!r}"
    )
    got = f("/", 92, 100, kuszob=95)
    assert got == "/: 92.0%", f"95-ös küszöbnél a 92% nem riaszt, de ez jött: {got!r}"


def check_output(solution, stdout):
    """a program pontosan a három sort írja ki"""
    want = ["/: 73.0%", "/var: 95.0% RIASZTÁS", "/mnt/usb: nincs adat"]
    got = [line.rstrip() for line in stdout.splitlines() if line.strip()]
    assert got == want, f"a kimenet ez kellene: {want}, de ez lett: {got}"
