def olvas(sorok):
    szovegek = [sor.decode("utf-8", errors="replace") for sor in sorok]
    regiek = [k for k, szoveg in enumerate(szovegek, start=1) if "\ufffd" in szoveg]
    for k in regiek:
        szovegek[k - 1] = sorok[k - 1].decode("cp1250", errors="replace")
    return szovegek, regiek
