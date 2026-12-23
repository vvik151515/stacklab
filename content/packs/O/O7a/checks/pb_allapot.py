"""O7a pb-allapot: a rövid állapot két oszlopa."""

# ruff: noqa: F821 - the check runner provides predicted


def check_first(solution, stdout):
    """az első oszlop"""
    predicted("commitban", 2, "az első oszlop szól az előkészített területről, ott számold a betűket")


def check_both(solution, stdout):
    """két különbség"""
    predicted("mindketto", "etlap.py", "mindkét oszlopában jel áll")
    predicted("egyik_sem", "jegyzet.txt", "amit a Git nem követ, azt nincs mihez hasonlítania")
