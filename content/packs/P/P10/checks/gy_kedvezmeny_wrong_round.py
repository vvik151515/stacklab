import csv
import json


def tablazatsor(rendeles):
    """Egy rendelésből a táblázat egy sora; ha egy tételnek nincs ára, ValueError."""
    db = 0
    osszeg = 0
    for tetel in rendeles["tetelek"]:
        if tetel.get("ar") is None:
            raise ValueError(f"nincs ára: {tetel['nev']}")
        db += tetel["db"]
        osszeg += tetel["db"] * tetel["ar"]
    kedvezmeny = rendeles.get("kedvezmeny") or 0
    vevo = rendeles.get("vevo") or {"nev": "vendég"}
    return {"szam": rendeles["szam"], "vevo": vevo["nev"], "db": db, "osszeg": round(osszeg * (100 - kedvezmeny) / 100)}


with open("rendelesek.json", encoding="utf-8") as f:
    rendelesek = json.load(f)

sorok = []
for rendeles in rendelesek:
    try:
        sorok.append(tablazatsor(rendeles))
    except ValueError:
        print("Hiányos rendelés:", rendeles["szam"])
sorok.sort(key=lambda sor: (-sor["osszeg"], sor["szam"]))

with open("rendelesek.csv", "w", encoding="utf-8", newline="") as f:
    iro = csv.DictWriter(f, fieldnames=["szam", "vevo", "db", "osszeg"], delimiter=";")
    iro.writeheader()
    for sor in sorok:
        iro.writerow(sor)
print(f"{len(sorok)} rendelés, {sum([sor['osszeg'] for sor in sorok])} Ft")
