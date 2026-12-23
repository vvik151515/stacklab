"""E2a gy-gondok: a jelszó összes baja, sorban."""

LONG, DIGIT, ONLY, NAME = (
    "legalább 12 karakter kell",
    "legyen benne számjegy",
    "ne csak számjegyből álljon",
    "ne legyen benne a neved",
)


def _eq(solution, jelszo, nev, want):
    got = solution.gondok(jelszo, nev)
    assert got == want, f"gondok({jelszo!r}, {nev!r}) értéke {want!r} kellene, de {got!r} lett"


def check_strong(solution, stdout):
    """az erős jelszó, a határon is"""
    _eq(solution, "abcdefghijk1", "Anna", [])
    _eq(solution, "123456-789012", "Anna", [])


def check_single(solution, stdout):
    """egyetlen baj"""
    _eq(solution, "abcdefghij1", "Anna", [LONG])
    _eq(solution, "abcdefghijkl", "Anna", [DIGIT])
    _eq(solution, "123456789012", "Anna", [ONLY])
    _eq(solution, "2024-Anna-jelszava", "anna", [NAME])
    _eq(solution, "2024-anna-jelszava", "Anna", [NAME])


def check_several(solution, stdout):
    """több baj egyszerre, a kért sorrendben"""
    _eq(solution, "anna1", "Anna", [LONG, NAME])
    _eq(solution, "Anna", "Anna", [LONG, DIGIT, NAME])
    _eq(solution, "1234", "Anna", [LONG, ONLY])
    _eq(solution, "", "Anna", [LONG, DIGIT])
