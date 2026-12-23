"""O7a gy-terv: egy közös repó szabályai."""

# ruff: noqa: F821 - the check runner provides predicted


def check_first(solution, stdout):
    """az első commit"""
    predicted("elso", ".gitignore és a program", "a kihagyás szabálya csak akkor véd, ha minden más előtt ott van")


def check_left_out(solution, stdout):
    """ami nem való bele"""
    predicted("kesz", "kihagyjuk", "a program bármikor újra elkészíti")
    predicted("jelszo", "kihagyjuk", "ami egyszer bekerült, az benne marad az előzményekben")


def check_size(solution, stdout):
    """méret és biztonság"""
    predicted("egyseg", "egy cikk vagy egy javítás", "akkora legyen, amekkorát egyben lehet visszavonni")
    predicted("elotte", "commit", "ehhez lehet visszatérni, és összehasonlítani is lehet vele")
