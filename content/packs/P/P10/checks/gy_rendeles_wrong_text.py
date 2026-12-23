import csv
import json


def tablazatsor(rendeles):
    """Egy rendelésből a táblázat egy sora, szótárként."""
    db = 0
    osszeg = 0
    for tetel in rendeles["tetelek"]:
        db += tetel["db"]
        osszeg += tetel["db"] * tetel["ar"]
    return {"szam": rendeles["szam"], "vevo": rendeles["vevo"]["nev"], "db": db, "osszeg": osszeg}


with open("rendelesek.json", encoding="utf-8") as f:
    rendelesek = json.load(f)

sorok = [tablazatsor(rendeles) for rendeles in rendelesek]
sorok.sort(key=lambda sor: (str(sor["osszeg"]), sor["szam"]))

with open("rendelesek.csv", "w", encoding="utf-8", newline="") as f:
    iro = csv.DictWriter(f, fieldnames=["szam", "vevo", "db", "osszeg"], delimiter=";")
    iro.writeheader()
    for sor in sorok:
        iro.writerow(sor)
print(f"{len(sorok)} rendelés, {sum([sor['osszeg'] for sor in sorok])} Ft")
