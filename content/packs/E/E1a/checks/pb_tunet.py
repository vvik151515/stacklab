"""E1a pb-tunet: tünet, ok vagy találgatás."""

# ruff: noqa: F821 - the check runner provides predicted


def check_seen(solution, stdout):
    """amit látni lehet"""
    predicted("a", "tünet", "ezt két néző tapasztalta, az okáról nem mond semmit")
    predicted("d", "tünet", "ez mérhető megfigyelés")


def check_cause(solution, stdout):
    """amit javítani lehet"""
    predicted("c", "ok", "megnevezi, melyik két lépés van rossz sorrendben")
    predicted("f", "ok", "megnevezi a hiányzó műveletet")


def check_guess(solution, stdout):
    """amiből nem következik próba"""
    predicted("b", "találgatás", "senki nem mérte meg, és nem mondja, mit kellene látni")
    predicted("e", "találgatás", "a „valami” szóval semmit sem lehet ellenőrizni")
