"""O7a v-git: szimulált Git."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_two_versions(solution, stdout):
    """az add utáni módosítás nem kerül a commitba"""
    steps = [("ír", "a.py", "1"), ("add", "a.py"), ("ír", "a.py", "2"), ("commit", "Első")]
    _eq(solution.futtat(steps), ({"a.py": "2"}, {"a.py": "1"}, ["Első"]), "a négy lépés")


def check_empty_commit(solution, stdout):
    """üres commit nem kerül a listába"""
    steps = [("commit", "Semmi"), ("ír", "a", "1"), ("commit", "Még semmi"), ("add", "a"), ("commit", "Egy"), ("commit", "Újra")]
    _eq(solution.futtat(steps), ({"a": "1"}, {"a": "1"}, ["Egy"]), "a hat lépés")


def check_restore(solution, stdout):
    """a restore az előkészített állapotból dolgozik"""
    steps = [("ír", "a", "1"), ("add", "a"), ("commit", "Egy"), ("ír", "a", "2"), ("add", "a"), ("ír", "a", "3"), ("restore", "a")]
    _eq(solution.futtat(steps), ({"a": "2"}, {"a": "1"}, ["Egy"]), "a hét lépés")


def check_staged(solution, stdout):
    """restore --staged: a munkamappa marad, az előkészítés visszaáll"""
    first = [("ír", "a", "1"), ("add", "a"), ("commit", "Egy"), ("ír", "a", "2"), ("add", "a")]
    steps = [*first, ("restore --staged", "a"), ("commit", "Kettő")]
    _eq(solution.futtat(steps), ({"a": "2"}, {"a": "1"}, ["Egy"]), "régi fájlnál")
    steps = [*first, ("ír", "b", "x"), ("add", "b"), ("restore --staged", "b"), ("commit", "Kettő")]
    _eq(solution.futtat(steps), ({"a": "2", "b": "x"}, {"a": "2"}, ["Egy", "Kettő"]), "új fájlnál")


def check_history(solution, stdout):
    """két fájl, két commit; a következő commit a másik fájlt is tartalmazza"""
    steps = [("ír", "a", "1"), ("ír", "b", "1"), ("add", "a"), ("commit", "A"), ("add", "b"), ("commit", "B"), ("ír", "b", "2")]
    _eq(solution.futtat(steps), ({"a": "1", "b": "2"}, {"a": "1", "b": "1"}, ["A", "B"]), "a hét lépés")
    _eq(solution.futtat([]), ({}, {}, []), "lépések nélkül")
