"""F3 pb-lanc: melyik állomáson romlott el."""

# ruff: noqa: F821 - the check runner provides predicted


def check_first(solution, stdout):
    """jó fájl, rossz szöveg a programban"""
    predicted("a", "beolvasás", "a fájl bájtjai még jók, a program szövege már nem")


def check_second(solution, stdout):
    """kérdőjel a fájlban"""
    predicted("b", "export", "a 3F már a fájlban is kérdőjel")


def check_third(solution, stdout):
    """jó szöveg, üres négyzet"""
    predicted("c", "megjelenítés", "a programban még minden jó")
