"""P9 pb-meddig: mi marad meg egy félbeszakadt try blokk után."""

# ruff: noqa: F821 - the check runner provides predicted


def check_kosar(solution, stdout):
    """a kosar"""
    predicted("kosar", ["3", "x", "4"], "a try blokk első sora az x körében is lefut, mielőtt az int elbukik; a tételek szövegek")


def check_osszeg(solution, stdout):
    """az osszeg"""
    predicted("osszeg", 7, "csak az a tétel számít bele, amelyet az int át tudott alakítani")


def check_hibas(solution, stdout):
    """a hibas"""
    predicted("hibas", 1, "hányszor jutott a program az except ágba?")
