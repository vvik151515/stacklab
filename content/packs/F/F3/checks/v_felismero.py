"""F3 v-felismero: szövegfájl kódolása a bájtjaiból."""

TEXTS = ("Győri fűtőmű, 1994. április", "Őrségi szőlőművelők egyesülete", "Tűzoltó-parancsnokság, Sárbogárd")


def _expect(solution, data, want, told):
    got = solution.kodolas(data)
    assert got == want, f"{told}: {want!r} kellene, de {got!r} lett"


def check_marked(solution, stdout):
    """BOM: utf-8-sig és utf-16, mindkét bájtsorrendben"""
    for text in TEXTS:
        _expect(solution, text.encode("utf-8-sig"), "utf-8-sig", "UTF-8 BOM-mal")
        _expect(solution, b"\xff\xfe" + text.encode("utf-16-le"), "utf-16", "UTF-16, kicsi elöl")
        _expect(solution, b"\xfe\xff" + text.encode("utf-16-be"), "utf-16", "UTF-16, nagy elöl")


def check_ascii(solution, stdout):
    """csak 128 alatti bájtok: ascii"""
    _expect(solution, b"Leltar 1994\x7f", "ascii", "ékezet nélküli szöveg")


def check_utf8(solution, stdout):
    """szabályos többbájtos sorozat: utf-8"""
    for text in (*TEXTS, "€", "\u0080"):
        _expect(solution, text.encode("utf-8"), "utf-8", f"{ascii(text)} UTF-8-ban")


def check_code_pages(solution, stdout):
    """cp1250 vagy cp852: amelyik magyarul olvasható"""
    for text in TEXTS:
        for name in ("cp1250", "cp852"):
            _expect(solution, text.encode(name), name, f"{ascii(text)} {name} kódolással")
    assert solution.kodolas(b"\x80") in ("cp1250", "cp852"), "a 0x80 bájt nem ASCII, és magában UTF-8-nak sem szabályos"
