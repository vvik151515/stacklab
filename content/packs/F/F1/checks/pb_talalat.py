"""F1 pb-talalat: lassú olvasások két és három hellyel."""

# ruff: noqa: F821 - the check runner provides predicted


def check_three(solution, stdout):
    """három hely"""
    predicted("lassu_harom_hely", 3, "három különböző sor van, és ennyi hely mellett egyik sem esik ki")


def check_two(solution, stdout):
    """két hely"""
    predicted("lassu_ket_hely", 5, "a 8. címnél kiesik a legrégebbi sor, pedig hamarosan megint kell")
