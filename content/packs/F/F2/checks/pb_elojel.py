"""F2 pb-elojel: a két olvasat."""

# ruff: noqa: F821 - the check runner provides predicted


def check_signed(solution, stdout):
    """254 előjelesen"""
    predicted("a", -2, "128-tól fölfelé 256-ot kell levonni")


def check_byte(solution, stdout):
    """a -3 mint bájt"""
    predicted("b", 253, "a negatív számhoz 256-ot adsz")


def check_bits(solution, stdout):
    """10000001"""
    predicted("c", -127, "a felső bit -128-at ér, a legalsó 1-et")
