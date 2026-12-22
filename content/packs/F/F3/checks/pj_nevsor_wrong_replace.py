import unicodedata

HELY = 24


def javit(nev):
    """Visszaalakítja a latin-1-ként olvasott UTF-8 szöveget; a hibátlant nem bántja."""
    if any(ord(karakter) > 255 for karakter in nev):
        return nev
    vissza = nev.encode("latin-1").decode("utf-8", errors="replace")
    return nev if "\ufffd" in vissza else vissza


def tisztit(nev):
    """Összevont ékezetek, a szavak között egy szóköz."""
    return " ".join(unicodedata.normalize("NFC", nev).split())


tagok = {}  # kisbetűs név -> kiírandó név
ismetlodes = 0
javitva = 0

while True:
    sor = input("Név (üres: vége): ")
    if not sor.strip():
        break
    javitott = sor.replace("Ã¡", "á").replace("Ã©", "é").replace("Ã³", "ó")
    if javitott != sor:
        javitva += 1
    nev = tisztit(javitott)
    if nev.lower() in tagok:
        ismetlodes += 1
    else:
        tagok[nev.lower()] = nev

print()
for nev in tagok.values():
    print(nev)
print(f"Tagok: {len(tagok)}")
print(f"Ismétlődés: {ismetlodes}")
print(f"Javítva: {javitva}")
for nev in tagok.values():
    if len(nev) > HELY:
        print(f"Nem fér ki: {nev} ({len(nev)})")
