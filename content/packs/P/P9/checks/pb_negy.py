"""P9 pb-negy: átalakítani, kezelni vagy javítani."""

# ruff: noqa: F821 - the check runner provides predicted


def check_a(solution, stdout):
    """a) tizedesvessző"""
    predicted("a", "átalakítani", "a 12,5 egy rendes mérés, el lehet olvasni, mennyi; mi kell hozzá, hogy a float is értse?")


def check_b(solution, stdout):
    """b) másik kulcs"""
    predicted("b", "javítani", "hasonlítsd össze betűről betűre a két kulcsot; ki írta be mindkettőt?")


def check_c(solution, stdout):
    """c) nem jött meg a fájl"""
    predicted("c", "kezelni", "a program nem tehet róla, és holnap is előfordulhat; mit csináljon ilyenkor?")


def check_d(solution, stdout):
    """d) nem volt mérés"""
    predicted("d", "kezelni", "a -- jelből nem lehet kiolvasni, hány fok volt, mert nem volt mérés")


def check_e(solution, stdout):
    """e) eggyel túl a végén"""
    predicted("e", "javítani", "háromelemű listánál mennyi a len(nevek), és mi a legnagyobb index?")
