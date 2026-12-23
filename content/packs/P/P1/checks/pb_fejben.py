"""P1 pb-fejben: öt kifejezés fejben."""

# ruff: noqa: F821 - the check runner provides predicted


def check_brackets(solution, stdout):
    """szorzás zárójel nélkül és zárójellel"""
    predicted("elso", 14, "a szorzás jön előbb, és az eredményét vonod le a 20-ból")
    predicted("masodik", 54, "a zárójel a kivonást hozza előre")


def check_power(solution, stdout):
    """2 * 3 ** 2"""
    predicted("harmadik", 18, "a hatványozás erősebb a szorzásnál, ezért csak a 3 kerül négyzetre")


def check_division(solution, stdout):
    """osztás összeadással, szorzással és kivonással"""
    predicted("negyedik", 6.0, "előbb az osztás, utána jön hozzá az 1")
    predicted("otodik", 60.0, "az osztás és a szorzás egyforma erős, ezért balról jobbra haladsz; a kivonás az utolsó")
