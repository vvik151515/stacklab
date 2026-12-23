"""P1 pb-ertek: három változó értéke hat értékadás után."""

# ruff: noqa: F821 - the check runner provides predicted


def check_used(solution, stdout):
    """az elhasznalt értéke"""
    predicted("elhasznalt", 50, "a 4. sor a régi értékhez ad hozzá 20-at")


def check_limit(solution, stdout):
    """a keret értéke"""
    predicted("keret", 70, "az 5. sor a marad akkori értékét kapja, azt pedig a 3. sor számolta ki")


def check_left(solution, stdout):
    """a marad értéke"""
    predicted("marad", 20, "a 6. sor újra kivon: melyik keret és melyik elhasznalt érvényes addigra?")
