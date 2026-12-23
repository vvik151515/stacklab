"""F3 pb-mezo: bájtban megadott hely."""

# ruff: noqa: F821 - the check runner provides predicted


def check_chars(solution, stdout):
    """karakterek"""
    predicted("karakter", 11, "a szóköz is karakter")


def check_bytes(solution, stdout):
    """bájtok"""
    predicted("bajt", 14, "három ékezetes betű van benne")


def check_fits(solution, stdout):
    """belefér-e"""
    predicted("belefer", "nem", "a 14 nagyobb 12-nél")
