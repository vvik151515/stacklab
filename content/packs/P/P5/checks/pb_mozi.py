"""P5 pb-mozi: mit ad vissza egy függvény."""

# ruff: noqa: F821 - the check runner provides predicted


def check_answers(solution, stdout):
    """döntés, számítás, szövegalkotás"""
    predicted("van_szabad_hely", "igaz-hamis", "eldöntendő kérdésre felel")
    predicted("jegy_ara", "szám", "a főprogram tovább számol vele")
    predicted("jegy_felirata", "szöveg", "a függvény összeállítja, a hívó dönti el, hová kerül")


def check_missing(solution, stdout):
    """keresés, amelynek néha nincs eredménye"""
    predicted("szomszedos_helyek", "szám vagy None", "telt háznál nincs ilyen sor")


def check_effect(solution, stdout):
    """ami csak kiír"""
    predicted("osszesito_kiirasa", "semmi", "a dolga a kiírás, a hívó nem vár tőle értéket")
