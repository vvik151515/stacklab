"""P3 pb-igazhamis: öt összehasonlítás fejben."""

# ruff: noqa: F821 - the check runner provides predicted


def check_equal(solution, stdout):
    """80 > 80 és 80 >= 80"""
    predicted("elso", False, "nagyobb-e egy szám önmagánál?")
    predicted("masodik", True, "a >= jelnek az is elég, ha a két oldal egyenlő")


def check_numbers(solution, stdout):
    """9 > 10"""
    predicted("harmadik", False, "itt két szám áll, idézőjel nélkül")


def check_texts(solution, stdout):
    """két szöveg: "9" > "10" és "Web01" == "web01" """
    predicted("negyedik", True, "a szövegeknél az első karakter dönt: melyik áll hátrébb, a 9 vagy az 1?")
    predicted("otodik", False, "a nagy W és a kis w két különböző karakter")
