def javit(szoveg):
    for rossz, jo in (("õ", "ő"), ("û", "ű"), ("Õ", "Ő"), ("Û", "Ű")):
        szoveg = szoveg.replace(rossz, jo)
    return szoveg
