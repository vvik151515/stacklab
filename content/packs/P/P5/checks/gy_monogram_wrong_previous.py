def monogram(nev):
    eredmeny = ""
    elozo = " "
    for karakter in nev:
        if elozo == " " and karakter != " ":
            eredmeny += karakter.upper() + ". "
            elozo = karakter
    return eredmeny.strip()
