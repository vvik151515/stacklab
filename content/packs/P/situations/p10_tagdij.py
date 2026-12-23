TITLE = "Tagdíjak új helyre"
CHAPTER = "P10"
OBJECTIVES = "P10.o7 P10.o1 P7.o3"

TASK = """
Egy klub eddig táblázatkezelőben tartotta a befizetéseket, tagonként több sorban. A `befizetes.csv` fejléce `tag;honap;osszeg`, és a fájl elején BOM van. Az új program JSON-t vár, de előtte látni szeretnék, mi lenne benne.

Írj programot, amely tagonként összegyűjti a befizetéseket, és tagonként egy sort ír ki névsorban, a JSON-ba kerülő szótár alakjában:

```text
{"tag": "$tag", "honapok": ["$h1", "$h2"], "osszesen": $osszeg}
```

- A `honapok` a befizetés sorrendjében álljon, az ékezetek maradjanak olvashatók.
- Ha egy sorban az összeg nem pozitív egész szám, vagy nem három mező van, a sor ne számítson bele, és a program **előbb** ezt írja ki: `Kimaradt: 4. sor`. A fejléc az 1. sor.
"""
SOLUTION = """
import csv
import json

tagok = {}
with open("befizetes.csv", encoding="utf-8-sig", newline="") as f:
    for szam, sor in enumerate(csv.DictReader(f, delimiter=";"), start=2):
        if None in sor or not (sor["osszeg"] or "").isdecimal() or int(sor["osszeg"]) == 0:
            print(f"Kimaradt: {szam}. sor")
            continue
        tag = tagok.setdefault(sor["tag"], {"tag": sor["tag"], "honapok": [], "osszesen": 0})
        tag["honapok"].append(sor["honap"])
        tag["osszesen"] += int(sor["osszeg"])

for nev in sorted(tagok):
    print(json.dumps(tagok[nev], ensure_ascii=False))
"""
WHY = """
A táblázatban egy tag több sorban szerepel, a JSON-ban egyetlen rekord lesz belőle, benne egy listával. Ez csoportosítás: név szerint szótár, és a sorok sorban beleírják a magukét.

A kimaradt sorok azért jelennek meg elöl, mert a csoportok csak a fájl végén készülnek el. Így a tagok listája már teljes, amikor kiírod.

A `DictReader` kétféleképpen jelzi a rossz mezőszámot: a hiányzó mező értéke `None`, a felesleges mezők pedig a `None` **kulcs** alá kerülnek.
"""
MISTAKES = [
    (
        "Minden befizetés új rekordot kezd, ezért a tagnál csak az utolsó hónap marad meg.",
        """
import csv
import json

tagok = {}
with open("befizetes.csv", encoding="utf-8-sig", newline="") as f:
    for szam, sor in enumerate(csv.DictReader(f, delimiter=";"), start=2):
        if None in sor or not (sor["osszeg"] or "").isdecimal() or int(sor["osszeg"]) == 0:
            print(f"Kimaradt: {szam}. sor")
            continue
        tag = {"tag": sor["tag"], "honapok": [], "osszesen": 0}
        tagok[sor["tag"]] = tag
        tag["honapok"].append(sor["honap"])
        tag["osszesen"] += int(sor["osszeg"])

for nev in sorted(tagok):
    print(json.dumps(tagok[nev], ensure_ascii=False))
""",
    ),
    (
        "A hosszabb sort is elfogadja. A negyedik mező a `None` kulcs alatt van, azt is meg kell nézni.",
        """
import csv
import json

tagok = {}
with open("befizetes.csv", encoding="utf-8-sig", newline="") as f:
    for szam, sor in enumerate(csv.DictReader(f, delimiter=";"), start=2):
        if not (sor["osszeg"] or "").isdecimal() or int(sor["osszeg"]) == 0:
            print(f"Kimaradt: {szam}. sor")
            continue
        tag = tagok.setdefault(sor["tag"], {"tag": sor["tag"], "honapok": [], "osszesen": 0})
        tag["honapok"].append(sor["honap"])
        tag["osszesen"] += int(sor["osszeg"])

for nev in sorted(tagok):
    print(json.dumps(tagok[nev], ensure_ascii=False))
""",
    ),
    (
        "Az ékezetek helyén kódok állnak. Az adat ugyanaz, de ember nem tudja elolvasni.",
        """
import csv
import json

tagok = {}
with open("befizetes.csv", encoding="utf-8-sig", newline="") as f:
    for szam, sor in enumerate(csv.DictReader(f, delimiter=";"), start=2):
        if None in sor or not (sor["osszeg"] or "").isdecimal() or int(sor["osszeg"]) == 0:
            print(f"Kimaradt: {szam}. sor")
            continue
        tag = tagok.setdefault(sor["tag"], {"tag": sor["tag"], "honapok": [], "osszesen": 0})
        tag["honapok"].append(sor["honap"])
        tag["osszesen"] += int(sor["osszeg"])

for nev in sorted(tagok):
    print(json.dumps(tagok[nev]))
""",
    ),
    (
        "A sorszámban nem számolta bele a fejlécet, ezért eggyel feljebb keresnék a hibát.",
        """
import csv
import json

tagok = {}
with open("befizetes.csv", encoding="utf-8-sig", newline="") as f:
    for szam, sor in enumerate(csv.DictReader(f, delimiter=";"), start=1):
        if None in sor or not (sor["osszeg"] or "").isdecimal() or int(sor["osszeg"]) == 0:
            print(f"Kimaradt: {szam}. sor")
            continue
        tag = tagok.setdefault(sor["tag"], {"tag": sor["tag"], "honapok": [], "osszesen": 0})
        tag["honapok"].append(sor["honap"])
        tag["osszesen"] += int(sor["osszeg"])

for nev in sorted(tagok):
    print(json.dumps(tagok[nev], ensure_ascii=False))
""",
    ),
]


HONAPOK = ["január", "február", "március", "április", "május", "június"]


def _file(*rows):
    return "\ufefftag;honap;osszeg\n" + "".join(row + "\n" for row in rows)


def make(rng):
    h1, h2 = rng.sample(HONAPOK, 2)
    a, b = rng.randint(10, 60) * 100, rng.randint(10, 60) * 100
    return {"tag": rng.choice(["Őri Pál", "Kiss Éva", "Ács Lea"]), "h1": h1, "h2": h2, "a": a, "b": b, "osszeg": a + b}


def cases(rng, v):
    mine = [f"{v['tag']};{v['h1']};{v['a']}", f"{v['tag']};{v['h2']};{v['b']}"]
    other = f"Tóth Ödön;{rng.choice(HONAPOK)};{rng.randint(10, 60) * 100}"
    bad = ["Zsiga;május;sok", "Zsiga;május", "Zsiga;május;500;készpénz", "Zsiga;május;0", "Zsiga;május;-300"]
    return [
        {"files": {"befizetes.csv": text}}
        for text in (
            _file(*mine),
            _file(mine[0], other, mine[1]),
            _file(*bad, *mine),
            _file(other, '"Dr. Vas; Ida";május;700', "Bea;május;x"),
            _file("Bea;május;1200.5", other),
        )
    ]
