"""D3 pb-uzenet: a minta vagy az adat a hibás."""

# ruff: noqa: F821 - the check runner provides predicted


def check_a(solution, stdout):
    """kimaradt rész"""
    predicted("a", "minta", "a sorok jók, csak a végük nem kapott jelet; hol kell javítani?")


def check_b(solution, stdout):
    """nem létező nap"""
    predicted("b", "adat", "az alak rendben van; van ilyen nap a naptárban?")


def check_c(solution, stdout):
    """felcserélt hónap és nap"""
    predicted("c", "minta", "a fájl többi sorában is 12-nél nagyobb szám áll középen; a forrás tévedhet mindig ugyanúgy?")


def check_d(solution, stdout):
    """nincs adat"""
    predicted("d", "adat", "a többi sor illik a mintára, ez az egy nem; ki lehet ebből olvasni egy napot?")


def check_e(solution, stdout):
    """megmaradt két jegy"""
    predicted("e", "minta", "minden sor ilyen, tehát a forrás következetes; hány jegyű évet vár a kis %y?")
