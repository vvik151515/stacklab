"""D3 pb-valassz: melyik beolvasás illik a forráshoz."""

# ruff: noqa: F821 - the check runner provides predicted


def check_log(solution, stdout):
    """szabványos naplósor"""
    predicted("naplo", "iso", "év, hónap, nap, T, idő, eltolás: ez a szabványos alak")


def check_table(solution, stdout):
    """német táblázat"""
    predicted("tablazat", "minta", "nem szabványos az alak, de a 28 csak nap lehet, tehát tudod, melyik szám mit jelent")


def check_partner(solution, stdout):
    """egyetlen, kétértelmű sor"""
    predicted("partner", "egyik sem", "mindkét sorrendben létező nap; honnan tudod, melyik a hónap?")


def check_old(solution, stdout):
    """elválasztó jel nélkül"""
    predicted("regi", "minta", "az alak a szabványostól eltér, de minden rész hossza rögzített")
