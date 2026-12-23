"""F2 pb-gyanus: honnan jön a furcsa szám."""

# ruff: noqa: F821 - the check runner provides predicted


def check_fridge(solution, stdout):
    """hűtőkamra"""
    predicted("huto", "előjel", "a szám alig marad el a 65 536-tól, és a hőmérséklet lehet negatív")


def check_degrees(solution, stdout):
    """a valódi hőmérséklet"""
    predicted("valodi_fok", -20, "vonj le 65 536-ot")


def check_counter(solution, stdout):
    """számláló"""
    predicted("szamlalo", "átfordulás", "a tegnapi érték közvetlenül 4 294 967 296 alatt volt")


def check_image(solution, stdout):
    """kép"""
    predicted("kep", "bájtsorrend", "ugyanaz a két bájt, fordítva")


def check_basket(solution, stdout):
    """kosár"""
    predicted("kosar", "tört", "a sok nulla utáni 4-es kerekítési maradék")
