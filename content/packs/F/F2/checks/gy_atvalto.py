"""F2 gy-atvalto: szövegből szám és számból szöveg, 2 és 16 közötti alapra."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_number(solution, stdout):
    """szamba: helyes érték több számrendszerben"""
    for text, base, want in (("11001000", 2, 200), ("C8", 16, 200), ("310", 8, 200), ("200", 10, 200), ("0", 2, 0), ("FFFF", 16, 65535), ("0012", 3, 5)):
        _eq(solution.szamba(text, base), want, f"szamba({text!r}, {base})")


def check_case(solution, stdout):
    """szamba: a kisbetű is jó"""
    _eq(solution.szamba("c8", 16), 200, "szamba('c8', 16)")
    _eq(solution.szamba("fF", 16), 255, "szamba('fF', 16)")


def check_invalid(solution, stdout):
    """szamba: hibás jegyre és üres szövegre None"""
    for text, base in (("12", 2), ("8", 8), ("A", 10), ("1G", 16), ("1 0", 2), ("-5", 10), ("", 10)):
        _eq(solution.szamba(text, base), None, f"szamba({text!r}, {base})")


def check_text(solution, stdout):
    """szovegbe: jegyek jó sorrendben, nagybetűvel"""
    for number, base, width, want in ((200, 2, 8, "11001000"), (200, 16, 2, "C8"), (6, 2, 1, "110"), (43981, 16, 4, "ABCD"), (5, 3, 1, "12")):
        _eq(solution.szovegbe(number, base, width), want, f"szovegbe({number}, {base}, {width})")


def check_width(solution, stdout):
    """szovegbe: elöl nullák, de a hosszabb szám teljes marad"""
    for number, base, width, want in ((5, 2, 8, "00000101"), (5, 16, 2, "05"), (0, 2, 4, "0000"), (300, 16, 2, "12C"), (256, 2, 8, "100000000")):
        _eq(solution.szovegbe(number, base, width), want, f"szovegbe({number}, {base}, {width})")


def check_zero(solution, stdout):
    """szovegbe: a nulla is legalább egy jegy"""
    _eq(solution.szovegbe(0, 2, 0), "0", "szovegbe(0, 2, 0)")
    _eq(solution.szovegbe(0, 10, 1), "0", "szovegbe(0, 10, 1)")
