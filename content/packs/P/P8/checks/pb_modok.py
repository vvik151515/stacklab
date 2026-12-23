"""P8 pb-modok: mi marad a fájlban az egyes módok után."""

# ruff: noqa: F821 - the check runner provides predicted


def check_elso(solution, stdout):
    """1.: a mód a hiányzó fájlnál is működik"""
    predicted("elso", 'egy\n', "az a mód létrehozza a fájlt; a sorvége jelet is írd oda")


def check_masodik(solution, stdout):
    """2.: hozzáfűzés"""
    predicted("masodik", 'egy\nkettő\n', "az a mód megtartja, ami volt, és a végére ír")


def check_harmadik(solution, stdout):
    """3.: a w és két write"""
    predicted("harmadik", 'három\nnégy\n', "a w a megnyitáskor ürít, utána a két írás egymás után kerül a fájlba")


def check_negyedik(solution, stdout):
    """4.: w, írás nélkül"""
    predicted("negyedik", '', "mikor ürít a w: a megnyitáskor vagy az első íráskor?")
