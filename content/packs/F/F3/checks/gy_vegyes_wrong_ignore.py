def olvas(sorok):
    szovegek = []
    regiek = []
    for sorszam, sor in enumerate(sorok, start=1):
        szoveg = sor.decode("utf-8", errors="ignore")
        if szoveg.encode("utf-8") != sor:
            szoveg = sor.decode("cp1250", errors="ignore")
            regiek.append(sorszam)
        szovegek.append(szoveg)
    return szovegek, regiek
