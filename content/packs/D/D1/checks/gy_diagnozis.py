"""D1 gy-diagnozis: az első kérdés, amely kizár valamit."""

# ruff: noqa: F821 - the check runner provides predicted


def check_place(solution, stdout):
    """hely és név"""
    predicted("anna", "pwd", "az üzenetben más mappa áll, mint amire számít")
    predicted("bence", "dir -Name", "a mappa jó, tehát a fájl neve lehet más")


def check_program(solution, stdout):
    """a program szövege"""
    predicted("csilla", "olvasd el a jelzett sort", "a program elindult, és az üzenet megadja a sort")
    predicted("dani", "mentsd el", "az üzenet a lemezen lévő fájlból idéz")


def check_other(solution, stdout):
    """ami nem a fájlban van"""
    predicted("emese", "python --version", "ugyanaz a szöveg, más eredmény: a két Python különbözhet")
