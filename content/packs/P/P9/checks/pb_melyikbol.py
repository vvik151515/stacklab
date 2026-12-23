"""P9 pb-melyikbol: melyik program viseli jobban az adott kérést."""

# ruff: noqa: F821 - the check runner provides predicted


def check_field(solution, stdout):
    """a hibás mező neve"""
    predicted("mezo_neve", "A", "melyik programban van külön ág a darabnak és külön az árnak?")


def check_fourth(solution, stdout):
    """még egy számmező"""
    predicted("negyedik_mezo", "B", "számold meg, hány új sor kell az egyikbe és a másikba egy újabb átalakításhoz")


def check_default(solution, stdout):
    """mezőnként más válasz"""
    predicted("darab_alapertek", "A", "a két mező hibájára most más a válasz; melyik program kezeli már külön őket?")


def check_list(solution, stdout):
    """egy közös válasz minden bajra"""
    predicted("sorszam_lista", "B", "minden bajra ugyanaz a válasz; melyikben van ennek egyetlen helye?")
