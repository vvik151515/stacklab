MAGYAR = "áéíóöőúüűÁÉÍÓÖŐÚÜŰ"

def kodolas(adat):
    """A legvalószínűbb kódolás neve."""
    if adat[:3] == b"\xef\xbb\xbf":
        return "utf-8-sig"
    if adat[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return "utf-16"
    if adat.decode("utf-8", errors="ignore").encode("utf-8") == adat:
        return "utf-8"
    if all(bajt < 128 for bajt in adat):
        return "ascii"
    return max(("cp1250", "cp852"), key=lambda nev: magyar_betuk(adat, nev))

def magyar_betuk(adat, nev):
    """Hány magyar ékezetes betű van ebben az olvasatban?"""
    return sum([k in MAGYAR for k in adat.decode(nev, errors="replace")])

for nev in ("ascii", "utf-8", "utf-8-sig", "utf-16", "cp1250", "cp852"):
    szoveg = "Leltar 1994" if nev == "ascii" else "Győri fűtőmű, 1994. április"
    print(f"{nev:>9} -> {kodolas(szoveg.encode(nev))}")
