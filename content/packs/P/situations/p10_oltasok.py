TITLE = "Állatorvosi kartonok"
CHAPTER = "P10"
OBJECTIVES = "P10.o7 P10.o3 D3.o2"

TASK = """
Egy állatorvos régi programja a `kartonok.json` fájlba mentett. Az új program táblázatot vár: `oltasok.csv`, vesszővel tagolva, `allat,oltas,datum` fejléccel, **oltásonként** egy sorral.

Írd meg az átalakítót. Az adatok így néznek ki:

```text
[{"nev": "$nev", "oltasok": [{"mi": "veszettség", "datum": "$datum"}]}, …]
```

- Az állatok és az oltások sorrendje maradjon.
- Ha az `oltasok` hiányzik vagy `null`, az állatnak nincs oltása; ez nem hiba.
- Ha egy dátum nem létező nap, vagy hiányzik, az az oltás ne kerüljön a táblázatba, hanem jelenjen meg a képernyőn: `Kimaradt: $nev, veszettség`.
- A legvégén: `3 sor kész, 1 kimaradt`.
"""
SOLUTION = """
import csv
import json
from datetime import date

with open("kartonok.json", encoding="utf-8") as f:
    kartonok = json.load(f)

kesz = 0
kimaradt = 0
with open("oltasok.csv", "w", encoding="utf-8", newline="") as f:
    iro = csv.writer(f)
    iro.writerow(["allat", "oltas", "datum"])
    for karton in kartonok:
        for oltas in karton.get("oltasok") or []:
            try:
                nap = date.fromisoformat(oltas.get("datum") or "")
            except ValueError:
                print(f"Kimaradt: {karton['nev']}, {oltas['mi']}")
                kimaradt += 1
                continue
            iro.writerow([karton["nev"], oltas["mi"], nap.isoformat()])
            kesz += 1
print(kesz, "sor kész,", kimaradt, "kimaradt")
"""
WHY = """
A két formátum alakja más: a JSON-ban az oltások az állat **alatt** vannak, a CSV-ben nincs „alatta”. Ezért az állat neve minden oltás sorába bekerül, és két ciklus kell: egy az állatoknak, egy az oltásoknak.

Az átalakítás akkor megbízható, ha a végén számot tudsz adni róla: ami bement, az vagy a táblázatban van, vagy a kimaradtak között. Ha a rossz dátumú sort csendben eldobnád, hónapokkal később derülne ki, hogy hiányzik egy oltás.

A sorokat a `csv` modul írja, mert egy névben vessző is lehet.
"""
MISTAKES = [
    (
        "A rossz dátumú oltást szó nélkül kihagyja. A táblázat szabályos, de senki nem tudja meg, hogy hiányzik belőle valami.",
        """
import csv
import json
from datetime import date

with open("kartonok.json", encoding="utf-8") as f:
    kartonok = json.load(f)

kesz = 0
kimaradt = 0
with open("oltasok.csv", "w", encoding="utf-8", newline="") as f:
    iro = csv.writer(f)
    iro.writerow(["allat", "oltas", "datum"])
    for karton in kartonok:
        for oltas in karton.get("oltasok") or []:
            try:
                nap = date.fromisoformat(oltas.get("datum") or "")
            except ValueError:
                kimaradt += 1
                continue
            iro.writerow([karton["nev"], oltas["mi"], nap.isoformat()])
            kesz += 1
print(kesz, "sor kész,", kimaradt, "kimaradt")
""",
    ),
    (
        "A dátumot nem ellenőrzi, csak átmásolja. A február 30. és a hiányzó dátum is a táblázatba kerül.",
        """
import csv
import json
from datetime import date

with open("kartonok.json", encoding="utf-8") as f:
    kartonok = json.load(f)

kesz = 0
kimaradt = 0
with open("oltasok.csv", "w", encoding="utf-8", newline="") as f:
    iro = csv.writer(f)
    iro.writerow(["allat", "oltas", "datum"])
    for karton in kartonok:
        for oltas in karton.get("oltasok") or []:
            iro.writerow([karton["nev"], oltas["mi"], oltas.get("datum")])
            kesz += 1
print(kesz, "sor kész,", kimaradt, "kimaradt")
""",
    ),
    (
        "Minden állatnál csak az első oltás kerül a táblázatba.",
        """
import csv
import json
from datetime import date

with open("kartonok.json", encoding="utf-8") as f:
    kartonok = json.load(f)

kesz = 0
kimaradt = 0
with open("oltasok.csv", "w", encoding="utf-8", newline="") as f:
    iro = csv.writer(f)
    iro.writerow(["allat", "oltas", "datum"])
    for karton in kartonok:
        for oltas in (karton.get("oltasok") or [])[:1]:
            try:
                nap = date.fromisoformat(oltas.get("datum") or "")
            except ValueError:
                print(f"Kimaradt: {karton['nev']}, {oltas['mi']}")
                kimaradt += 1
                continue
            iro.writerow([karton["nev"], oltas["mi"], nap.isoformat()])
            kesz += 1
print(kesz, "sor kész,", kimaradt, "kimaradt")
""",
    ),
    (
        "Az első rossz dátumnál befejezi az állat oltásait, a mögötte álló jók is elvesznek.",
        """
import csv
import json
from datetime import date

with open("kartonok.json", encoding="utf-8") as f:
    kartonok = json.load(f)

kesz = 0
kimaradt = 0
with open("oltasok.csv", "w", encoding="utf-8", newline="") as f:
    iro = csv.writer(f)
    iro.writerow(["allat", "oltas", "datum"])
    for karton in kartonok:
        for oltas in karton.get("oltasok") or []:
            try:
                nap = date.fromisoformat(oltas.get("datum") or "")
            except ValueError:
                print(f"Kimaradt: {karton['nev']}, {oltas['mi']}")
                kimaradt += 1
                break
            iro.writerow([karton["nev"], oltas["mi"], nap.isoformat()])
            kesz += 1
print(kesz, "sor kész,", kimaradt, "kimaradt")
""",
    ),
]


import json


def make(rng):
    nev = rng.choice(["Bodri", "Cirmos", "Rozi", "Morzsa", "Füles"])
    return {"nev": nev, "datum": f"2026-0{rng.randint(1, 9)}-{rng.randint(10, 28)}"}


def cases(rng, v):
    good = {"nev": v["nev"], "oltasok": [{"mi": "veszettség", "datum": v["datum"]}]}
    comma = {
        "nev": "Mici, a macska",
        "oltasok": [
            {"mi": "macskanátha", "datum": f"2026-11-{rng.randint(10, 30)}"},
            {"mi": "veszettség", "datum": "2027-01-04"},
        ],
    }
    bad = {
        "nev": "Tappancs",
        "oltasok": [
            {"mi": "parvo", "datum": "2026-02-30"},
            {"mi": "veszettség"},
            {"mi": "kombinált", "datum": v["datum"]},
            {"mi": "lyme", "datum": None},
        ],
    }
    empty = [{"nev": "A"}, {"nev": "B", "oltasok": None}, {"nev": "C", "oltasok": []}]
    return [
        {"files": {"kartonok.json": json.dumps(rows, ensure_ascii=False)}}
        for rows in ([good], [comma, good], [bad, comma], empty, [])
    ]
