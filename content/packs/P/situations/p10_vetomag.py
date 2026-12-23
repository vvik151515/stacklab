TITLE = "Vetőmag tavaszra"
CHAPTER = "P10"
OBJECTIVES = "P10.o1 P6.o3"

TASK = """
Egy kertészet a készletét táblázatkezelőből menti a `vetomag.csv` fájlba. A fejléce `fajta;ar;csomag`, a `fajta` nevében pontosvessző is előfordulhat, az ár pedig tizedesvesszővel szerepel: `$ar`.

Írj programot, amely fajtánként kiírja a készlet értékét (ár szorozva a csomagok számával) két tizedessel, majd a végén az összeget:

```text
$nev: $minta Ft
Összesen: $minta Ft
```

A fájl UTF-8 kódolású, és BOM is lehet az elején. A sorok sorrendje maradjon.
"""
SOLUTION = """
import csv

osszes = 0
with open("vetomag.csv", encoding="utf-8-sig", newline="") as f:
    for sor in csv.DictReader(f, delimiter=";"):
        ertek = float(sor["ar"].replace(",", ".")) * int(sor["csomag"])
        print(f"{sor['fajta']}: {ertek:.2f} Ft")
        osszes += ertek
print(f"Összesen: {osszes:.2f} Ft")
"""
WHY = """
Három dolgot kell elmondani a programnak a fájlról: az elválasztó jel `;`, az elején BOM lehet (`utf-8-sig`), és a tizedesvessző helyére pont kell a `float` előtt.

A `split(";")` addig jónak látszik, amíg minden fajta neve egyszerű. Az idézőjelbe tett név viszont pontosvesszőt is tartalmazhat, és azt csak a `csv` modul kezeli.
"""
MISTAKES = [
    (
        "A sorokat `split` darabolja. Ha a fajta nevében pontosvessző van, a sor eggyel több részre esik, és az ár helyén a név másik fele áll.",
        """
osszes = 0
with open("vetomag.csv", encoding="utf-8-sig") as f:
    for sor in f.read().splitlines()[1:]:
        reszek = sor.split(";")
        ertek = float(reszek[-2].replace(",", ".")) * int(reszek[-1])
        print(f"{reszek[0]}: {ertek:.2f} Ft")
        osszes += ertek
print(f"Összesen: {osszes:.2f} Ft")
""",
    ),
    (
        "Az ár törtrészét levágta. Az összeg minden tört árú fajtánál kisebb a valódinál.",
        """
import csv

osszes = 0
with open("vetomag.csv", encoding="utf-8-sig", newline="") as f:
    for sor in csv.DictReader(f, delimiter=";"):
        ertek = int(sor["ar"].split(",")[0]) * int(sor["csomag"])
        print(f"{sor['fajta']}: {ertek:.2f} Ft")
        osszes += ertek
print(f"Összesen: {osszes:.2f} Ft")
""",
    ),
    (
        "BOM nélküli fájlra készült. Ha az elején ott a BOM, az első oszlop neve nem `fajta`, és a program `KeyError` hibával megáll.",
        """
import csv

osszes = 0
with open("vetomag.csv", encoding="utf-8", newline="") as f:
    for sor in csv.DictReader(f, delimiter=";"):
        ertek = float(sor["ar"].replace(",", ".")) * int(sor["csomag"])
        print(f"{sor['fajta']}: {ertek:.2f} Ft")
        osszes += ertek
print(f"Összesen: {osszes:.2f} Ft")
""",
    ),
]


def _file(rows, bom="\ufeff"):
    return bom + "fajta;ar;csomag\n" + "".join(f"{nev};{ar};{db}\n" for nev, ar, db in rows)


def make(rng):
    egesz, db = rng.randint(3, 19) * 100, rng.randint(2, 9)
    return {
        "nev": rng.choice(["retek", "sárgarépa", "petrezselyem", "zsálya"]),
        "ar": f"{egesz},5",
        "db": db,
        "minta": f"{(egesz + 0.5) * db:.2f}",
    }


def cases(rng, v):
    first = [(v["nev"], v["ar"], v["db"])]
    second = [
        ('"saláta; fejes"', "390,25", rng.randint(2, 8)),
        ("borsó", rng.randint(200, 900), 4),
        ('"bab; ""lila"""', "1000,75", 2),
    ]
    third = [("tök", "0,5", rng.randint(10, 99)), ("paprika", "1250", 0)]
    return [
        {"files": {"vetomag.csv": text}}
        for text in (_file(first), _file(second), _file(second[:2], bom=""), _file(third), _file([]))
    ]
