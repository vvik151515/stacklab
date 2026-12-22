def szetvag(fajlnev):
    nev, pont, vege = fajlnev.rpartition(".")
    return nev, vege


for nev in ["tabor.2026.jpg", "README", ".gitignore"]:
    print(szetvag(nev))
