"""P7 pb-kulcs: a kérdésből kulcs és gyűjtött érték."""

# ruff: noqa: F821 - the check runner provides predicted


def check_busy(solution, stdout):
    """melyik órában jön a legtöbb rendelés"""
    predicted("forgalom_kulcs", "óra", "a kész jelentés minden sora egy-egy időszakról szól; melyikről?")
    predicted("forgalom_gyujt", "darab", "rendelésekről kérdeznek, nem pénzről")


def check_income(solution, stdout):
    """melyik ital mennyi bevételt hozott"""
    predicted("bevetel_kulcs", "ital", "miről szól a jelentés egy sora?")
    predicted("bevetel_gyujt", "összeg", "bevételről kérdeznek, nem arról, hányszor kérték")


def check_served(solution, stdout):
    """milyen italokat vitt ki egy-egy pincér"""
    predicted("kivitt_kulcs", "pincér", "az 'egy-egy' szó mutatja, miről szól egy sor")
    predicted("kivitt_gyujt", "lista", "a válaszban felsorolás van, nem szám")
