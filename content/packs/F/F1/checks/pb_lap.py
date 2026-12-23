"""F1 pb-lap: címfordítás laptáblával."""

# ruff: noqa: F821 - the check runner provides predicted


def check_page(solution, stdout):
    """a lap száma"""
    predicted("lap", 1, "1250 // 1000")


def check_address(solution, stdout):
    """a valódi cím"""
    predicted("valodi", 7250, "a laphoz tartozó keret eleje, plusz a lapon belüli hely")


def check_missing(solution, stdout):
    """nincs bejegyzés"""
    predicted("van_2100", False, "melyik lapon volna, és van-e ilyen kulcs a táblában?")
