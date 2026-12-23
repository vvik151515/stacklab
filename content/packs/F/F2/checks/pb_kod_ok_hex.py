def kod(piros, zold, kek):
    szoveg = "#"
    for szin in (piros, zold, kek):
        jegyek = hex(szin)[2:].upper()
        if len(jegyek) == 1:
            jegyek = "0" + jegyek
        szoveg += jegyek
    return szoveg
