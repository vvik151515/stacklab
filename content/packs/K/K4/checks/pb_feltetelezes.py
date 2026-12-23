"""K4 pb-feltetelezes: melyik kérés mit tör meg."""

# ruff: noqa: F821 - the check runner provides predicted


def check_breaks(solution, stdout):
    """ami megtör egy feltételezést"""
    predicted("paholy", "B", "az ár már a helytől is függ")
    predicted("vasarnap", "C", "ugyanaz a hely két előadáson is foglalt lehet")
    predicted("babzsak", "A", "egy helyhez két név tartozna")


def check_fits(solution, stdout):
    """ami elfér"""
    predicted("udvozles", "egyik sem", "csak egy szöveg változik")


def check_first(solution, stdout):
    """az első lépés"""
    predicted("elso", "jellemző teszt", "teszt nélkül nem látnád, ha az átalakítás elront valamit")
