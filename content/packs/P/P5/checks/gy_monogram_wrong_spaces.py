def monogram(nev):
    eredmeny = ""
    elozo = " "
    for karakter in nev:
        if elozo == " ":
            eredmeny += karakter.upper() + ". "
        elozo = karakter
    return eredmeny.strip()
