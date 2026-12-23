def olvas(sorok):
    szovegek = []
    regiek = []
    for sorszam, sor in enumerate(sorok):
        szoveg = sor.decode("utf-8", errors="replace")
        if "\ufffd" in szoveg:
            szoveg = sor.decode("cp1250", errors="replace")
            regiek.append(sorszam)
        szovegek.append(szoveg)
    return szovegek, regiek
