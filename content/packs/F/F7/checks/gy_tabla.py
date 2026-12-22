"""F7 gy-tabla: textwrap.shorten a leírásából."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_word_edge(solution, stdout):
    """szóhatáron vág, és … kerül a végére"""
    for text, width, want in (
        ("Leszállás a hátsó ajtónál", 15, "Leszállás a…"),
        ("Leszállás a hátsó ajtónál", 18, "Leszállás a hátsó…"),
        ("Kérjük, a jegyet érvényesítse", 10, "Kérjük, a…"),
    ):
        _eq(solution.kijelzo(text, width), want, f"kijelzo({text!r}, {width})")


def check_fits(solution, stdout):
    """ami elfér, marad; a szóközök egyre csökkennek"""
    for text, width, want in (("Vége", 4, "Vége"), ("A  34-es   járat", 14, "A 34-es járat"), ("", 5, "")):
        _eq(solution.kijelzo(text, width), want, f"kijelzo({text!r}, {width})")


def check_long_word(solution, stdout):
    """az első szó sem fér el"""
    for text, width, want in (("Végállomás", 6, "Végál…"), ("  Végállomás felé", 6, "Végál…"), ("Busz jön", 4, "Bus…")):
        _eq(solution.kijelzo(text, width), want, f"kijelzo({text!r}, {width})")
