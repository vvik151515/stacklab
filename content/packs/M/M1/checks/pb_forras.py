"""M1 pb-forras: melyik állítást mivel lehet ellenőrizni."""

# ruff: noqa: F821 - the check runner provides predicted


def check_past(solution, stdout):
    """ami megtörtént"""
    predicted("mentes", "napló", "a befejezés idejét a napló őrzi")
    predicted("indulas", "napló", "az újraindulásokat a napló őrzi")


def check_present(solution, stdout):
    """ami most ellenőrizhető"""
    predicted("fajl", "fájlrendszer", "ott látszik, hogy most is megvan-e, és mekkora")
    predicted("program", "futtatás", "egy program viselkedését kipróbálni kell")


def check_opinion(solution, stdout):
    """amit nem lehet megmérni"""
    predicted("hangulat", "ember", "egy vélemény megítéléséhez ember kell")
