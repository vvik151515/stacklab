"""F2 pb-sorrend: két bájt kétféle sorrendben."""

# ruff: noqa: F821 - the check runner provides predicted


def check_big(solution, stdout):
    """nagyobb elöl"""
    predicted("nagy", 256, "az első bájt 256-szor annyit ér")


def check_little(solution, stdout):
    """kisebb elöl"""
    predicted("kicsi", 1, "most az első bájt a kisebb helyi értékű")


def check_network(solution, stdout):
    """a hálózat szokása"""
    predicted("halozat", "nagy", "ahogy mi is írjuk a számokat")
