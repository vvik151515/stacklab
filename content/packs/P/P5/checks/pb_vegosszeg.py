"""P5 pb-vegosszeg: a függvény visszaadja az árat."""


def check_value(solution, stdout):
    """tetel: visszaadja a darab és az egységár szorzatát"""
    for darab, ar, want in ((3, 450, 1350), (2, 1200, 2400), (0, 99, 0)):
        got = solution.tetel(darab, ar)
        assert got == want, f"tetel({darab}, {ar}) értéke {want} kellene, de {got!r} lett"


def check_output(solution, stdout):
    """a program csak a végösszeget írja ki"""
    assert stdout.strip() == "Összesen: 3750", (
        f"egyetlen sort vártam: 'Összesen: 3750', ez jött: {stdout.strip()!r}"
    )
