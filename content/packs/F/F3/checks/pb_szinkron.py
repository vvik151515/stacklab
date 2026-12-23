"""F3 pb-szinkron: két fájlnévlista összevetése, bontott ékezetekkel."""

import unicodedata


def _expect(solution, mac, szerver, want):
    before = (list(mac), list(szerver))
    got = solution.osszevet(mac, szerver)
    assert isinstance(got, tuple | list) and len(got) == 2, f"egy párt várunk: (darab, lista), de {got!r} lett"
    assert (got[0], got[1]) == want, (
        f"osszevet({ascii(mac)}, {ascii(szerver)}) értéke {want!r} kellene, de {got!r} lett"
    )
    assert (mac, szerver) == before, "a függvény megváltoztatta a kapott listát"


def check_example(solution, stdout):
    """a feladat példája"""
    mac = ["ko\u0308szo\u0308nto\u030b.docx", "a\u0301rlista.xlsx", "logo.png"]
    _expect(solution, mac, ["köszöntő.docx", "logo.png", "régi.txt"], (2, ["régi.txt", "árlista.xlsx"]))


def check_other_side(solution, stdout):
    """a szerveren is lehet bontott ékezet"""
    bontott = unicodedata.normalize("NFD", "tűző.txt")
    _expect(solution, ["tűző.txt"], [bontott], (1, []))
    _expect(solution, [], [bontott], (0, ["tűző.txt"]))


def check_same_and_empty(solution, stdout):
    """üres listák és teljes egyezés"""
    _expect(solution, [], [], (0, []))
    _expect(solution, ["b.txt", "a.txt"], ["a.txt", "b.txt"], (2, []))


def check_order(solution, stdout):
    """mindkét oldal eltérései egy rendezett listában"""
    _expect(solution, ["d", "b", "x"], ["c", "x", "a"], (1, ["a", "b", "c", "d"]))
