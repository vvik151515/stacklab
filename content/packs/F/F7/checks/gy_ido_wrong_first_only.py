def szamjegyek(szoveg):
    return szoveg != "" and all(jel in "0123456789" for jel in szoveg)


def ido_hibak(szoveg):
    egesz, pont, tort = szoveg.partition(".")
    if pont and not szamjegyek(tort):
        return ["alak"]
    reszek = egesz.split(":")
    if len(reszek) != 3 or not all(len(resz) == 2 and szamjegyek(resz) for resz in reszek):
        return ["alak"]
    hatarok = [("óra", 23), ("perc", 59), ("másodperc", 60)]
    return [nev for (nev, legtobb), resz in zip(hatarok, reszek) if int(resz) > legtobb][:1]


for proba in ["10:15:00", "10:15", "24:61:00", "10:15:00.5", "10:15:00."]:
    print(proba, ido_hibak(proba))
