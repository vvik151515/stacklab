"""E2a pb-dontes: négy kapott függvény sorsa."""

# ruff: noqa: F821 - the check runner provides predicted


def check_ready(solution, stdout):
    """ahol megvan a bizonyíték"""
    predicted("a", "elfogadom", "minden mondathoz van bizonyíték, és érted")
    predicted("b", "javítom", "egyetlen hiba van, és pontosan tudod, hol")


def check_not_ready(solution, stdout):
    """ahol nincs"""
    predicted("c", "elvetem", "a javítás hosszabb volna, mint újraírni")
    predicted("d", "még nem", "a kapott teszt a kóddal egy forrásból való, te még nem néztél meg semmit")
