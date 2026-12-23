"""F1 pb-peldanyok: folyamatok összesítése programonként."""


def _expect(solution, szoveg, want):
    got = solution.osszesit(szoveg)
    assert got == want, f"osszesit({szoveg!r}) értéke {want!r} kellene, de {got!r} lett"


def check_example(solution, stdout):
    """a feladat adatai"""
    szoveg = "webszerver 812 96\nböngésző 4120 310\nadatbázis 1044 420\nböngésző 4388 145\nwebszerver 813 96\nböngésző 5012 88"
    _expect(solution, szoveg, [("böngésző", 3, 543), ("adatbázis", 1, 420), ("webszerver", 2, 192)])


def check_numbers(solution, stdout):
    """eltérő hosszúságú számok: a memória számként összegződik"""
    _expect(solution, "a 1 9\nb 2 100\na 3 8", [("b", 1, 100), ("a", 2, 17)])


def check_tie(solution, stdout):
    """egyforma memóriánál a név dönt"""
    _expect(solution, "szolg 7 50\nbolt 8 50\nmail 9 60", [("mail", 1, 60), ("bolt", 1, 50), ("szolg", 1, 50)])


def check_empty(solution, stdout):
    """üres szöveg"""
    _expect(solution, "", [])
