"""E1a pb-honnan: visszafelé a None értéktől a forrásáig."""

# ruff: noqa: F821 - the check runner provides predicted


def check_list(solution, stdout):
    """a lista a max előtt"""
    predicted("hosszak", [200, None, 245], "játszd le a masodperc függvényt mindhárom idővel; mit ad vissza, ha az if hamis?")


def check_song(solution, stdout):
    """melyik dal"""
    predicted("dal", "Eső", "melyik idő nem felel meg az if feltételének?")


def check_place(solution, stdout):
    """hol született a rossz érték"""
    predicted("hol", "masodperc", "ne azt a helyet keresd, ahol kiderült, hanem azt, ahol a jó időből None lett")


def check_what(solution, stdout):
    """mi hiányzik"""
    predicted("mi", "egy return", "a függvény végigfut hiba nélkül, csak nem ad vissza semmit")
