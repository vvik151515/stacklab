import unicodedata


def osszevet(mac, szerver):
    itt = {unicodedata.normalize("NFC", nev) for nev in mac}
    ott = {unicodedata.normalize("NFC", nev) for nev in szerver}
    return len(itt & ott), sorted(itt - ott)
