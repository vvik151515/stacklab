TITLE = "Mindig ugyanaz az üzenet"
CHAPTER = "P10"
OBJECTIVES = "P10.o4 P9.o2"
KIND = "debug"

TASK = """
Egy étterem az `etlap.json` alapján írja ki az árakat. Ha a szakács szerkeszti a fájlt, gyakran megáll a program, és mindig ezt írja: `Rossz a fájl.` Ebből senki nem tudja, mit kell kijavítani.

Alakítsd át a hibakezelést úgy, hogy a két eset különváljon:

- ha a szöveg **nem szabályos JSON**, a program álljon le ezzel az üzenettel: `etlap.json, $sor. sor: nem szabályos JSON` (a sorszám az, amelyiket az értelmező megadja);
- ha egy étel ára nem pozitív egész szám, írja ki, hogy `Rossz ár: $etel`, és folytassa a következővel.

A jó sorok alakja maradjon: `$etel: $ar Ft`.
"""
STARTER = """
import json

try:
    with open("etlap.json", encoding="utf-8") as f:
        etlap = json.load(f)
    for etel in etlap:
        if etel["ar"] <= 0:
            raise ValueError
        print(f"{etel['nev']}: {etel['ar']} Ft")
except Exception:
    raise SystemExit("Rossz a fájl.")
"""
SOLUTION = """
import json

try:
    with open("etlap.json", encoding="utf-8") as f:
        etlap = json.load(f)
except json.JSONDecodeError as hiba:
    raise SystemExit(f"etlap.json, {hiba.lineno}. sor: nem szabályos JSON")

for etel in etlap:
    ar = etel["ar"]
    if isinstance(ar, int) and not isinstance(ar, bool) and ar > 0:
        print(f"{etel['nev']}: {ar} Ft")
    else:
        print("Rossz ár:", etel["nev"])
"""
WHY = """
A régi `try` blokkban két különböző baj volt együtt. A hibás **alak** a beolvasásnál derül ki, egyszer, és utána nincs mit folytatni. A hibás **tartalom** ételenként derül ki, és a többi étel attól még jó.

Ezért az egyik a ciklus előtt áll, és leállítja a programot, a másik a cikluson belül, és csak szól. A `JSONDecodeError` a sor számát is tudja (`lineno`), csak eddig senki nem írta ki.
"""
MISTAKES = [
    (
        "A rossz árnál is leáll. Egyetlen elgépelt ár miatt a többi étel sem jelenik meg.",
        """
import json

try:
    with open("etlap.json", encoding="utf-8") as f:
        etlap = json.load(f)
except json.JSONDecodeError as hiba:
    raise SystemExit(f"etlap.json, {hiba.lineno}. sor: nem szabályos JSON")

for etel in etlap:
    ar = etel["ar"]
    if isinstance(ar, int) and not isinstance(ar, bool) and ar > 0:
        print(f"{etel['nev']}: {ar} Ft")
    else:
        raise SystemExit("Rossz ár: " + etel["nev"])
""",
    ),
    (
        "Az árat `int` alakítja át, ezért a szövegként megadott árat is elfogadja, a tört árat pedig csendben levágja.",
        """
import json

try:
    with open("etlap.json", encoding="utf-8") as f:
        etlap = json.load(f)
except json.JSONDecodeError as hiba:
    raise SystemExit(f"etlap.json, {hiba.lineno}. sor: nem szabályos JSON")

for etel in etlap:
    try:
        ar = int(etel["ar"])
    except (ValueError, TypeError):
        ar = 0
    if ar > 0:
        print(f"{etel['nev']}: {ar} Ft")
    else:
        print("Rossz ár:", etel["nev"])
""",
    ),
    (
        "A hibás alaknál az oszlop számát írta ki a soré helyett. A `lineno` a sor, a `colno` az oszlop.",
        """
import json

try:
    with open("etlap.json", encoding="utf-8") as f:
        etlap = json.load(f)
except json.JSONDecodeError as hiba:
    raise SystemExit(f"etlap.json, {hiba.colno}. sor: nem szabályos JSON")

for etel in etlap:
    ar = etel["ar"]
    if isinstance(ar, int) and not isinstance(ar, bool) and ar > 0:
        print(f"{etel['nev']}: {ar} Ft")
    else:
        print("Rossz ár:", etel["nev"])
""",
    ),
]


import json


def _file(*rows):
    return (
        "[\n" + ",\n".join("  " + json.dumps({"nev": nev, "ar": ar}, ensure_ascii=False) for nev, ar in rows) + "\n]\n"
    )


def make(rng):
    etel = rng.choice(["gulyás", "lecsó", "rántotta", "pogácsa", "túrós csusza"])
    return {"etel": etel, "ar": rng.randint(9, 45) * 100, "sor": rng.randint(3, 6)}


def cases(rng, v):
    good = _file((v["etel"], v["ar"]), ("leves", rng.randint(5, 20) * 100))
    mixed = _file(("a", 0), ("b", "1200"), ("c", 990.5), (v["etel"], v["ar"]), ("d", None), ("e", True))
    rows = [("x" * k, 100 * k) for k in range(1, 7)]
    broken = (
        _file(*rows).replace("},\n", "}\n", v["sor"] - 2)
        if v["sor"] == 3
        else "\n" * (v["sor"] - 3) + '[\n  {"nev": "x", "ar": 100}\n  {"nev": "y"}\n]'
    )
    trailing = '[\n  {"nev": "x", "ar": 100},\n]\n'
    return [{"files": {"etlap.json": text}} for text in (good, mixed, broken, trailing, "")]
