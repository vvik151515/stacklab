"""D3 pb-helyi: falióra vagy stopper."""

# ruff: noqa: F821 - the check runner provides predicted


def check_museum(solution, stdout):
    """a múzeum nyitása"""
    predicted("muzeum", "állás", "a látogatók a faliórát nézik; mit szólnának, ha óraátállítás után 11-kor nyitna?")


def check_code(solution, stdout):
    """a belépési kód"""
    predicted("kod", "eltelt", "az elküldéstől számítva kell mérni; ehhez falióra kell vagy stopper?")


def check_report(solution, stdout):
    """a reggeli jelentés"""
    predicted("jelentes", "állás", "az olvasók 7-kor jönnek, a saját órájuk szerint")


def check_parking(solution, stdout):
    """a parkolás díja"""
    predicted("parkolas", "eltelt", "azért fizetsz, amennyit ott álltál")


def check_alarm(solution, stdout):
    """a hallgató szerver"""
    predicted("riasztas", "eltelt", "a 90 perc valódi perceket jelent; mi történne a riasztással, amikor az óra ugrik egyet?")
