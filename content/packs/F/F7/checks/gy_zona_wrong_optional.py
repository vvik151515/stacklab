def szamjegyek(szoveg):
    return szoveg != "" and all(jel in "0123456789" for jel in szoveg)


def ketjegyu(szoveg):
    return len(szoveg) == 2 and szamjegyek(szoveg)


def ido_hibak(szoveg):
    egesz, pont, tort = szoveg.partition(".")
    if pont and not szamjegyek(tort):
        return ["alak"]
    reszek = egesz.split(":")
    if len(reszek) != 3 or not all(ketjegyu(resz) for resz in reszek):
        return ["alak"]
    hatarok = [("óra", 23), ("perc", 59), ("másodperc", 60)]
    hibak = []
    for (nev, legtobb), resz in zip(hatarok, reszek):
        if int(resz) > legtobb:
            hibak.append(nev)
    return hibak


def teljes_hibak(szoveg):
    if szoveg[-1:] in ("Z", "z"):
        return ido_hibak(szoveg[:-1])
    ido, eltolas = szoveg[:-6], szoveg[-6:]
    if eltolas[:1] not in ("+", "-"):
        return ido_hibak(szoveg)
    hibak = ido_hibak(ido)
    eltolas_hibai = ido_hibak(eltolas[1:] + ":00")
    if "alak" in hibak or "alak" in eltolas_hibai:
        return ["alak"]
    if eltolas_hibai:
        hibak.append("eltolás")
    return hibak


for proba in ["10:15:00Z", "10:15:00+02:00", "10:15:00", "25:15:00-24:00"]:
    print(proba, teljes_hibak(proba))
