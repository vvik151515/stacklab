import unicodedata


def osszevet(mac, szerver):
    itt = [unicodedata.normalize("NFC", nev) for nev in mac]
    ott = [unicodedata.normalize("NFC", nev) for nev in szerver]
    csak = [nev for nev in itt if nev not in ott] + [nev for nev in ott if nev not in itt]
    return len([nev for nev in itt if nev in ott]), sorted(csak)
