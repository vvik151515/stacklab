"""P5 gy-riaszto: új paraméter úgy, hogy a régi hívások ne változzanak."""


def _function(solution, name):
    f = getattr(solution, name, None)
    assert callable(f), f"nem találom a {name} függvényt: a neve pontosan ez legyen"
    return f


def check_old_calls(solution, stdout):
    """a régi hívások ugyanazt adják, mint eddig"""
    f = _function(solution, "lemezsor")
    cases = (
        (("/", 365, 500), {}, "/: 73.0%"),
        (("/", 73, 100, 70), {}, "/: 73.0% RIASZTÁS"),
        (("/var", 92, 100), {"kuszob": 95}, "/var: 92.0%"),
        (("/var", 85, 100), {}, "/var: 85.0%"),
        (("/home", 899, 1000), {}, "/home: 89.9%"),
        (("/mnt/usb", 0, 0), {}, "/mnt/usb: nincs adat"),
        (("/uj", 0, 500), {}, "/uj: 0.0%"),
    )
    for args, named, want in cases:
        shown = ", ".join([*(repr(a) for a in args), *(f"{k}={v}" for k, v in named.items())])
        got = f(*args, **named)
        assert got == want, f"a lemezsor({shown}) értéke eddig {want!r} volt, most {got!r}"


def check_warning(solution, stdout):
    """a figyelem szint: elérve, alatta, és a riasztás fölötte"""
    f = _function(solution, "lemezsor")
    for used, want in ((80, "FIGYELEM"), (89, "FIGYELEM"), (90, "RIASZTÁS")):
        got = f("/var", used, 100, figyelem=80)
        assert got == f"/var: {used}.0% {want}", f"{used}%, figyelem=80: {want} kellene a végére, de {got!r} lett"
    got = f("/var", 79, 100, figyelem=80)
    assert got == "/var: 79.0%", f"79%, figyelem=80: felirat nélkül kellene, de {got!r} lett"
    got = f("/var", 0, 0, figyelem=80)
    assert got == "/var: nincs adat", f"0 méretnél a figyelem szinttel is 'nincs adat' kellene, de {got!r} lett"


def check_zero_level(solution, stdout):
    """a 0 is megadott szint"""
    got = _function(solution, "lemezsor")("/", 5, 100, figyelem=0)
    assert got == "/: 5.0% FIGYELEM", (
        f"figyelem=0 mellett minden lemezre figyelni kell, de {got!r} lett: is None vizsgálattal különböztesd meg"
    )


def check_count(solution, stdout):
    """riasztasok: akárhány sorból megszámolja a RIASZTÁS végűeket"""
    f = _function(solution, "riasztasok")
    assert f() == 0, f"sorok nélkül 0 kellene, de {f()!r} lett"
    lines = ("/: 73.0%", "/var: 95.0% RIASZTÁS", "/home: 85.0% FIGYELEM", "/tmp: 99.0% RIASZTÁS")
    assert f(*lines) == 2, f"a {lines} sorokban 2 riasztás van, de {f(*lines)!r} jött"
    got = f("RIASZTÁS: 12.0%")
    assert got == 0, f"csak a sor vége számít, a 'RIASZTÁS: 12.0%' nem riasztás, de {got!r} jött"
