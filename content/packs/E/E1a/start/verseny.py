folder.write(
    "verseny.py",
    '''def masodperc(ido):
    perc, mp = ido.split(":")
    return int(perc) * 60 + int(mp)


def atlag(idok):
    osszeg = sum(masodperc(ido) for ido in idok)
    return osszeg / len(idok)


def osszesites(csapatok):
    for nev, idok in csapatok.items():
        print(nev, atlag(idok))


osszesites({"Kék": ["24:10", "26:30"], "Piros": ["25:05", "DNF"]})
''',
)
