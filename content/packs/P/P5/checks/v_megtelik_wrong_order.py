import math

def napok_megtelesig(foglalt, meret, naponta):
    """Hányadik napon telik meg a lemez; 0, ha tele van; None, ha nem nő."""
    if naponta <= 0:
        return None
    if foglalt >= meret:
        return 0
    return math.ceil((meret - foglalt) / naponta)

def jelentes(nev, foglalt, meret, naponta=0):
    """Egy szerver sora az előrejelzésben."""
    napok = napok_megtelesig(foglalt, meret, naponta)
    if napok is None:
        return f"{nev}: nem telik meg"
    if napok == 0:
        return f"{nev}: megtelt"
    return f"{nev}: {napok} nap múlva telik meg"

print(jelentes("DB01", 365, 500, 20))
print(jelentes("WEB01", 120, 500))
print(jelentes("LOG01", 500, 500, naponta=5))
print(jelentes("MAIL01", 400, 500, 20))
