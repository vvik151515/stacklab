"""F2 pb-oszt: átváltás osztogatással."""

# ruff: noqa: F821 - the check runner provides predicted


def check_remainders(solution, stdout):
    """a maradékok"""
    predicted("maradekok", "11001", "az első maradék a 19 : 2 osztásé, az utolsó az 1 : 2 osztásé")


def check_binary(solution, stdout):
    """a kettes alak"""
    predicted("kettes", "10011", "a maradékokat visszafelé kell olvasni")
