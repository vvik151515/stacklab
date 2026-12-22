def monogram(nev):
    return "".join(resz[0] for resz in nev.replace("  ", " ").split(" "))


def teszt(monogram):
    esetek = [("Kiss Anna", "KA"), ("Kovács Éva Mária", "KÉM"), ("Nagy  Béla", "NB")]
    for nev, vart in esetek:
        kapott = monogram(nev)
        assert kapott == vart, f"{nev!r}: {vart} kellene, de {kapott} lett"


teszt(monogram)
print("rendben")
