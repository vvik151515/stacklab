def monogram(nev):
    eredmeny = ""
    for karakter in nev:
        if karakter != karakter.lower():
            eredmeny += karakter + ". "
    return eredmeny.strip()
