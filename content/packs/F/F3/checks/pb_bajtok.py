"""F3 pb-bajtok: karakterek és bájtok száma."""

# ruff: noqa: F821 - the check runner provides predicted


def check_chars(solution, stdout):
    """len a szövegen"""
    predicted("karakter", 5, "a len kódpontokat számol")


def check_bytes(solution, stdout):
    """len a bájtokon"""
    predicted("bajt", 7, "három ASCII-betű és két ékezetes")


def check_euro(solution, stdout):
    """5 €"""
    predicted("ar", 5, "a szóköz is egy bájt, az euró jele három")
