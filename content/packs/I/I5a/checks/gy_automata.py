"""I5a gy-automata: szabályzatból terv."""

# ruff: noqa: F821 - the check runner provides predicted


def check_order(solution, stdout):
    """sorrend és elutasítás"""
    predicted("elso", "súly", "amit nem vesznek át, annak nem kell hely")
    predicted("elutasit", "suly > 20", "over: a 20 kg még belefér")


def check_replace(solution, stdout):
    """az instead"""
    predicted("tele", "a boltba viszi", "az instead cserét jelent, nem elutasítást")


def check_reminder(solution, stdout):
    """az emlékeztető"""
    predicted("emlekezteto", "nap == 3 and not atvette", "csak az utolsó napon, és csak ha még ott a csomag")


def check_gap(solution, stdout):
    """amiről a leírás hallgat"""
    predicted("hianyzik", "mi lesz a csomaggal a 4. napon", "a másik kettőre van mondat a szabályzatban")
