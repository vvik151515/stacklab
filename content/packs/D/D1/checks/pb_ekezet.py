"""D1 pb-ekezet: a fájl rossz, vagy csak az olvasata?"""

# ruff: noqa: F821 - the check runner provides predicted


def check_file(solution, stdout):
    """ami a fájlban megvan"""
    predicted("anna", "a fájl jó", "a szerkesztő jól olvassa, csak a terminál választott másik táblázatot")
    predicted("bence", "átmenteni", "az e1 a régi kódolás á betűje, tehát a betű megvan a fájlban")


def check_lost(solution, stdout):
    """ami a fájlból is elveszett"""
    predicted("csilla", "újra beírni", "nyolc betű, nyolc bájt: a kérdőjelek magában a fájlban vannak")


def check_screen(solution, stdout):
    """a képernyő és a lemez"""
    predicted("dani", "átmenteni", "ő nem mentett, ezért a lemezen még az eredeti bájtok vannak")
    predicted("emese", "újra beírni", "a mentés azt írta a fájlba, ami a képernyőn volt")
