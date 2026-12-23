"""P6 gy-ketadat: a harmadik mező végigfut a programon."""


def check_read(solution, stdout):
    """beolvas: (név, lemez, memória) tuple-ök"""
    got = solution.beolvas("web01:73:40;db01:91:88")
    want = [("web01", 73, 40), ("db01", 91, 88)]
    assert got == want, f"a beolvas értéke {want} kellene, de {got!r} lett"


def check_old(solution, stdout):
    """beolvas: régi sor memória nélkül, és üres szöveg"""
    for text, want in (("mail01:40", [("mail01", 40, 0)]), ("a:1;b:2:3", [("a", 1, 0), ("b", 2, 3)]), ("", [])):
        try:
            got = solution.beolvas(text)
        except (ValueError, IndexError) as exc:
            got = type(exc).__name__
        assert got == want, f"a beolvas({text!r}) értéke {want} kellene, de {got!r} lett"


def check_worse(solution, stdout):
    """legtelibbek: a rosszabbik érték dönt, egyezésnél a név"""
    data = [("a", 90, 10), ("c", 20, 95), ("b", 60, 60), ("d", 95, 5)]
    got = [server[0] for server in solution.legtelibbek(list(data), 4)]
    assert got == ["c", "d", "a", "b"], (
        f"a sorrend c, d, a, b kellene (95, 95, 90 és 60 a rosszabbik érték), de {got} lett"
    )
    assert len(solution.legtelibbek(list(data))) == 2, "a darab alapértéke maradjon 2"


def check_untouched(solution, stdout):
    """legtelibbek: a kapott lista változatlan"""
    data = [("a", 1, 2), ("b", 5, 0), ("c", 3, 9)]
    solution.legtelibbek(data)
    assert data == [("a", 1, 2), ("b", 5, 0), ("c", 3, 9)], "a függvény a hívó listáját is átrendezte"


def check_report(solution, stdout):
    """jelentes: a rosszabbik érték a név mellett"""
    got = solution.jelentes([("db01", 91, 88), ("web01", 20, 73)])
    assert got == "db01 91%, web01 73%", f"'db01 91%, web01 73%' kellene, de {got!r} lett"
    assert solution.jelentes([]) == "", "üres listára üres szöveg kell"
