"""P8 pb-utvonal: az útvonal részei."""

# ruff: noqa: F821 - the check runner provides predicted


def check_nev(solution, stdout):
    """nev: az utolsó rész"""
    predicted("nev", 'tenger.part.jpg', "a name az útvonal utolsó része, kiterjesztéssel együtt")


def check_veg(solution, stdout):
    """veg: a kiterjesztés"""
    predicted("veg", '.jpg', "az utolsó ponttól kezdődik, és a pont is hozzátartozik")


def check_alap(solution, stdout):
    """alap: a stem"""
    predicted("alap", 'tenger.part', "csak az utolsó kiterjesztés marad el")


def check_mappa(solution, stdout):
    """mappa: a szülő neve"""
    predicted("mappa", 'nyaralas', "a parent az egész út az utolsó rész nélkül; annak mi az utolsó része?")


def check_masik(solution, stdout):
    """masik: új fájl ugyanabban a mappában"""
    predicted("masik", 'hegy.jpg', "az összeillesztett út utolsó része a kérdés")
