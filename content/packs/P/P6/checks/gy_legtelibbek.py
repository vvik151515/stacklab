"""P6 gy-legtelibbek: szövegből adat, rendezés két szempont szerint, egy sor jelentés."""


def _function(solution, name):
    f = getattr(solution, name, None)
    assert callable(f), f"nem találom a {name} függvényt: a neve pontosan ez legyen"
    return f


def check_read(solution, stdout):
    """beolvas: (név, százalék) tuple-ök listája"""
    f = _function(solution, "beolvas")
    for text, want in (
        ("web01:73;db01:91;mail01:40", [("web01", 73), ("db01", 91), ("mail01", 40)]),
        ("fw01:5", [("fw01", 5)]),
    ):
        got = f(text)
        assert got == want, (
            f"a beolvas({text!r}) értéke {want} kellene, de {got!r} lett: tuple-ök kellenek, a százalék szám"
        )


def check_read_empty(solution, stdout):
    """beolvas: üres szövegre üres lista"""
    try:
        got = _function(solution, "beolvas")("")
    except ValueError:
        got = "ValueError"
    assert got == [], f"üres szövegre [] kellene, de ez jött: {got!r}. Mit ad a ''.split(';')?"


def check_order(solution, stdout):
    """legtelibbek: csökkenő sorrend, a 100% van elöl"""
    got = _function(solution, "legtelibbek")([("a", 91), ("b", 100), ("c", 9)], 3)
    want = [("b", 100), ("a", 91), ("c", 9)]
    assert got == want, f"ez kellene: {want}, de ez lett: {got!r}"


def check_tie(solution, stdout):
    """legtelibbek: egyforma százaléknál a név dönt"""
    got = _function(solution, "legtelibbek")([("web01", 91), ("db01", 91), ("mail01", 95)], 3)
    want = [("mail01", 95), ("db01", 91), ("web01", 91)]
    assert got == want, f"egyezésnél név szerinti sorrend kell: {want}, de ez lett: {got!r}"


def check_count(solution, stdout):
    """legtelibbek: a darab paraméter számít, alapból 2"""
    f = _function(solution, "legtelibbek")
    data = [("a", 1), ("b", 2), ("c", 3)]
    for args, want in (((), 2), ((1,), 1), ((3,), 3), ((10,), 3), ((0,), 0)):
        got = len(f(data, *args))
        assert got == want, f"{want} elem kellene, ha a darab {args[0] if args else 'nincs megadva'}, de {got} jött"


def check_untouched(solution, stdout):
    """legtelibbek: a kapott lista változatlan marad"""
    data = [("a", 1), ("b", 2), ("c", 3)]
    _function(solution, "legtelibbek")(data)
    assert data == [("a", 1), ("b", 2), ("c", 3)], "a függvény a hívó listáját is átrendezte: sorted kell, nem sort"


def check_report(solution, stdout):
    """jelentes: vesszővel elválasztott szöveg"""
    f = _function(solution, "jelentes")
    got = f([("db01", 91), ("web01", 73)])
    assert got == "db01 91%, web01 73%", f"'db01 91%, web01 73%' kellene, de {got!r} lett"
    assert f([]) == "", f"üres listára üres szöveg kellene, de {f([])!r} lett"


def check_program(solution, stdout):
    """a program kiírja a két legtelibb szervert"""
    got = stdout.strip()
    assert got == "db01 91%, web01 73%", f"a kimenet 'db01 91%, web01 73%' kellene, de ez lett: {got!r}"
