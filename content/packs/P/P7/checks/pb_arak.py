"""P7 pb-arak: felvétel, csere, kivétel, get és in."""

# ruff: noqa: F821 - the check runner provides predicted


def check_popped(solution, stdout):
    """kivett: amit a pop visszaad"""
    predicted("kivett", 890, "a pop a kulcshoz tartozó értéket adja vissza, nem a kulcsot")


def check_get(solution, stdout):
    """sajt: hiányzó kulcs alapértékkel"""
    predicted("sajt", 0, "a get hiányzó kulcsnál a második argumentumát adja")


def check_length(solution, stdout):
    """darab: hány pár maradt"""
    predicted("darab", 2, "a meglévő kulcs új értéke nem új pár, a get pedig nem vesz fel semmit")


def check_in(solution, stdout):
    """van_450: az in a kulcsokat nézi"""
    predicted("van_450", False, "a 450 érték, nem kulcs; az in melyiket nézi?")
