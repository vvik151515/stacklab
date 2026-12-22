"""E1a pb-hely: a legalsó saját hely egy visszakövetésben."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


OWN = '  File "a, b.py", line 14, in <module>\n    x()\n  File "a, b.py", line 6, in atlag\n    y()\n'
LIB = '  File "…\\Lib\\statistics.py", line 510, in mean\n    raise\n'


def check_example(solution, stdout):
    """a minta"""
    _eq(solution.hely(solution.SZOVEG), ("atlag", 6), "hely(SZOVEG)")


def check_own(solution, stdout):
    """könyvtári sor nélkül a legalsó hely, vesszős fájlnévvel is"""
    _eq(solution.hely("Traceback (most recent call last):\n" + OWN + "ValueError: rossz"), ("atlag", 6), "az érték")


def check_between(solution, stdout):
    """saját kód a könyvtár fölött és alatt is: a legalsó saját számít"""
    text = "Traceback\n" + LIB + OWN + LIB + '  File "Lib.py", line 3, in kulcs\n    z()\n' + LIB + "KeyError: 1"
    _eq(solution.hely(text), ("kulcs", 3), "az érték")


def check_none(solution, stdout):
    """nincs saját sor"""
    _eq(solution.hely("Traceback\n" + LIB + "KeyError: 1"), None, "az érték")
    _eq(solution.hely(""), None, "üres szövegnél az érték")
