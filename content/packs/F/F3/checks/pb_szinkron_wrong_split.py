import unicodedata


def osszevet(mac, szerver):
    itt = {unicodedata.normalize("NFD", nev) for nev in mac}
    ott = {unicodedata.normalize("NFD", nev) for nev in szerver}
    return len(itt & ott), sorted(itt ^ ott)
