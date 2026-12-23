"""P6 pb-visszaolvas: átalakító és szűrő listaértelmezés."""

# ruff: noqa: F821 - the check runner provides predicted


def check_lengths(solution, stdout):
    """a: minden szó hossza"""
    predicted("a", [4, 2, 5, 2], "minden szóhoz egy szám kerül a listába")


def check_filtered(solution, stdout):
    """b: a végén álló if kihagy"""
    predicted("b", ["alma", "körte"], "a kétbetűs szavakra a feltétel hamis, ezek kimaradnak")


def check_replaced(solution, stdout):
    """c: az elöl álló if választ"""
    predicted("c", ["alma", "rövid", "körte", "rövid"], "az elöl álló if nem hagy ki semmit, csak másik értéket ad")
