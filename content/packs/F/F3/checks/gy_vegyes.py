"""F3 gy-vegyes: soronként UTF-8 vagy cp1250."""


def _expect(solution, sorok, want):
    before = list(sorok)
    got = solution.olvas(sorok)
    assert isinstance(got, tuple | list) and len(got) == 2, f"egy párt várunk: (szövegek, sorszámok), de {got!r} lett"
    assert (list(got[0]), list(got[1])) == want, f"olvas({before!r}) értéke {want!r} kellene, de {got!r} lett"
    assert sorok == before, "a függvény megváltoztatta a kapott listát"


def check_example(solution, stdout):
    """a feladat példája"""
    sorok = [b"Sz\xe9p hely!", "Köszönjük".encode(), b"OK"]
    _expect(solution, sorok, (["Szép hely!", "Köszönjük", "OK"], [1]))


def check_mixed(solution, stdout):
    """váltakozó sorok, a régiek ő és ű betűvel"""
    szovegek = ["Győri fűtő", "Győri fűtő", "Egerből", "Tűzoltó Őrs", "", "Pécs"]
    kodolasok = ["utf-8", "cp1250", "cp1250", "utf-8", "cp1250", "cp1250"]
    sorok = [szoveg.encode(nev) for szoveg, nev in zip(szovegek, kodolasok, strict=True)]
    _expect(solution, sorok, (szovegek, [2, 3, 6]))


def check_unknown(solution, stdout):
    """a cp1250 táblázatából is hiányzó bájt helyén a helyettesítő jel áll"""
    _expect(solution, [b"ny\xe1r \x81"], (["nyár \ufffd"], [1]))


def check_empty(solution, stdout):
    """üres fájl"""
    _expect(solution, [], ([], []))
