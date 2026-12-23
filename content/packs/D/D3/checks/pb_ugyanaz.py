"""D3 pb-ugyanaz: ugyanaz a pillanat-e."""

# ruff: noqa: F821 - the check runner provides predicted


def check_a(solution, stdout):
    """+01:00 és Z"""
    predicted("a", True, "vedd le az első eltolását: 12:00 - 1:00")


def check_b(solution, stdout):
    """két különböző eltolás"""
    predicted("b", True, "mindkettőből vedd le a saját eltolását, és azokat hasonlítsd össze")


def check_c(solution, stdout):
    """egyforma óraállás"""
    predicted("c", False, "az óra állása egyforma, de az első 11:00 világidő; és a második?")


def check_d(solution, stdout):
    """két különböző nap"""
    predicted("d", True, "0:30 - 1:00 az előző napra esik; a mínuszos eltolást hozzá kell adni")


def check_e(solution, stdout):
    """melyik volt előbb"""
    predicted("elobb_e", "első", "a tokióiból kilencet kell levonni, a másikból egyet; melyik kap kisebb világidőt?")
