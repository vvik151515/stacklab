"""O7a pb-csoport: egy commit, egy gondolat."""

# ruff: noqa: F821 - the check runner provides predicted


def check_scoring(solution, stdout):
    """a pontozás"""
    predicted("a", "pontozás", "ez maga a javítás")
    predicted("d", "pontozás", "a minta a javítást bizonyítja, vele együtt értelmes")


def check_questions(solution, stdout):
    """a kérdések"""
    predicted("b", "kérdések", "új kérdéssor")
    predicted("e", "kérdések", "a mondat az új kérdésekről szól, nem számít, hogy másik fájlban van")


def check_noise(solution, stdout):
    """ami nem kell"""
    predicted("c", "kimarad", "próbakiírás, senkinek sem hasznos")
