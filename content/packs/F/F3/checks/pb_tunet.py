"""F3 pb-tunet: mi hozható vissza."""

# ruff: noqa: F821 - the check runner provides predicted


def check_double(solution, stdout):
    """SzabÃ³"""
    predicted("a", "javítható", "mind a két bájt megvan, csak külön betűnek látod")


def check_rhomb(solution, stdout):
    """Szab�"""
    predicted("b", "elveszett", "a rombusz minden hibás bájt helyén ugyanaz")


def check_question(solution, stdout):
    """Szab?"""
    predicted("c", "elveszett", "a kérdőjelből nem derül ki, melyik betű volt")


def check_wave(solution, stdout):
    """Õrség"""
    predicted("d", "javítható", "az Õ egy konkrét bájtból jött")
