"""P6 pb-varolista: öt művelet egy listán."""

# ruff: noqa: F821 - the check runner provides predicted


def check_popped(solution, stdout):
    """kivett: amit a pop(0) visszaad"""
    predicted("kivett", "A", "a pop(0) az első elemet veszi ki, és azt is adja vissza")


def check_rest(solution, stdout):
    """hossz és masodik: a lista a végén B, E, D"""
    predicted("hossz", 3, "négy elem volt, egyet kivettél, egyet beszúrtál, egyet töröltél")
    predicted("masodik", "E", "az insert(1, ...) az 1. hely elé szúr, a B mögé")
