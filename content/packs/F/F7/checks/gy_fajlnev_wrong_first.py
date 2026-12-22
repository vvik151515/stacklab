def szetvag(fajlnev):
    nev, pont, vege = fajlnev.partition(".")
    if nev == "":
        return fajlnev, ""
    return nev, vege


for nev in ["tabor.2026.jpg", "README", ".gitignore"]:
    print(szetvag(nev))
