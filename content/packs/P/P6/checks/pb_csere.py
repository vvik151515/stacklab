"""P6 pb-csere: a jobb oldal készül el előbb."""

# ruff: noqa: F821 - the check runner provides predicted


def check_swapped(solution, stdout):
    """a és b"""
    predicted("a", 5, "az a a b régi értékét kapja")
    predicted("b", 7, "az a + b még a régi a-val számol: 2 + 5")


def check_middle(solution, stdout):
    """kozepe: a maradék, listában"""
    predicted("kozepe", [7, 1], "az első és az utolsó elem külön nevet kap, a csillagosé a kettő közötti rész")
