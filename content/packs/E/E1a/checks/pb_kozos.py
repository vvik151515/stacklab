"""E1a pb-kozos: a jó esetek zárják ki a hamis gyanúkat."""

# ruff: noqa: F821 - the check runner provides predicted


def check_weekend(solution, stdout):
    """nem a hétvége"""
    predicted("nem_a_hetvege", 5, "olyan sor kell, ahol az ár rossz, pedig nem szombat és nem vasárnap")


def check_discount(solution, stdout):
    """a kedvezmény működik"""
    predicted("nem_a_kedvezmeny", 4, "olyan sor kell, ahol valaki elmúlt 65 éves, és jó árat kapott")


def check_age(solution, stdout):
    """az előidéző kor"""
    predicted("kor", 65, "mi az, ami a két rossz sorban ugyanaz?")


def check_condition(solution, stdout):
    """a feltétel a programban"""
    predicted("feltetel", "kor > 65", "melyik feltétel ad jót 70 évesnek, de rosszat annak, aki éppen 65?")
