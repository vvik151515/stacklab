"""F1 pb-becsles: egymás után vagy egyszerre."""

# ruff: noqa: F821 - the check runner provides predicted


def check_how(solution, stdout):
    """hogyan állnak össze az idők"""
    predicted("hogyan", "összeg", "a következő kép kérése csak akkor indul, amikor az előző megjött")


def check_time(solution, stdout):
    """az oldal ideje"""
    predicted("ido_s", 6.3, "negyven oda-vissza út, plusz a kirajzolás, másodpercben")


def check_largest(solution, stdout):
    """a legnagyobb tag"""
    predicted("nagy_tag", "hálózat", "6 másodperc vagy 0,3 másodperc?")


def check_together(solution, stdout):
    """ha egyszerre indulnak"""
    predicted("egyszerre_s", 0.45, "a kérések közül csak egy ideje számít, de a kirajzolás utánuk jön")
