"""P5 gy-leltar: két hiba, egy korai return és egy globális név."""


def check_digits(solution, stdout):
    """szamjegyek: az egész szöveget megszámolja"""
    for text, want in (("NB-2026-0042", 8), ("NB-12", 2), ("7", 1), ("abc", 0)):
        got = solution.szamjegyek(text)
        assert got == want, f"a szamjegyek({text!r}) értéke {want} kellene, de {got!r} lett: mikor fut le a return?"


def check_empty(solution, stdout):
    """szamjegyek: üres szövegre 0"""
    got = solution.szamjegyek("")
    assert got == 0, f"üres szövegben 0 számjegy van, de {got!r} jött: a return a ciklus után álljon"


def check_argument(solution, stdout):
    """ervenyes: a kapott szöveget vizsgálja, nem a globális kod változót"""
    for text, want in (
        ("NB-2026-0042", True),
        ("NB-12", False),
        ("NYOMTATO", False),
        ("PC-00417", True),
        ("1234", False),
    ):
        got = solution.ervenyes(text)
        assert got is want, (
            f"az ervenyes({text!r}) értéke {want} kellene, de {got!r} lett: a függvény a paraméterét nézi, vagy a kod változót?"
        )


def check_length(solution, stdout):
    """ervenyes: a min_hossz paraméter számít"""
    assert solution.ervenyes("A-1234", 6) is True, "az ervenyes('A-1234', 6) érvényes: 6 karakter, 4 számjegy"
    assert solution.ervenyes("A-1234", min_hossz=7) is False, "az ervenyes('A-1234', min_hossz=7) túl rövid"


def check_output(solution, stdout):
    """a program kimenete: False, majd True"""
    want = ["NB-12 False", "NB-2026-0042 True"]
    got = [line.strip() for line in stdout.splitlines() if line.strip()]
    assert got == want, f"a kimenet ez kellene: {want}, de ez lett: {got}"
