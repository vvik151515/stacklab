"""O7a pb-szerzo: melyik cím kerül a commitba."""

# ruff: noqa: F821 - the check runner provides predicted


def check_nearer(solution, stdout):
    """a repó saját címe"""
    predicted("uszoda_elso", "uszoda", "ennek a projektnek saját címe van, és az erősebb a gépénél")
    predicted("uszoda_masodik", "uszoda", "a gép beállítása változott, a projekté nem")


def check_moment(solution, stdout):
    """a gép címe, a commit pillanatában"""
    predicted("kviz_masodik", "uj", "saját cím nélkül a gép mostani beállítása számít")
    predicted("kviz_elso", "anna", "egy kész commitban a cím már nem változik")
