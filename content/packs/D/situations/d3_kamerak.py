TITLE = "Ki volt ott előbb?"
CHAPTER = "D3"
OBJECTIVES = "D3.o6 D3.o3"
KIND = "debug"

TASK = """
Egy raktár három kamerája külön naplóba ír, a `kamerak` mappába. A naplók sora: időpont ISO-alakban, eltolással, egy szóköz, majd az esemény. Az egyik kamera világidőben jegyez, a másik kettő budapesti időben.

Egy program összefésüli őket. Az őr szerint a sorrend lehetetlen: `$egyik` hamarabb jelez mozgást, mint ahogy `$masik` szerint bárki megérkezett volna. Azt is állítja, hogy hiányzik egy bejegyzés, amelyet a kamera képernyőjén látott.

Keresd meg mindkét hibát, és javítsd ki:

- a sorrend a valódi időrend legyen; azonos pillanatnál a kamera neve, azon belül a naplóbeli sorrend döntsön;
- az időpont a kiírásban maradjon olyan, amilyen a naplóban volt;
- ami nem értelmezhető vagy nincs eltolása, az a lista után jelenjen meg: `Nem értelmezhető: kapu, 2. sor`, a kamerák nevének sorrendjében.
"""
STARTER = """
from datetime import datetime
from pathlib import Path

sorok = []
for fajl in Path("kamerak").glob("*.log"):
    with open(fajl, encoding="utf-8") as f:
        for sor in f:
            mikor, koz, esemeny = sor.strip().partition(" ")
            try:
                datetime.fromisoformat(mikor)
                sorok.append(f"{mikor} {fajl.stem}: {esemeny}")
            except ValueError:
                pass

for sor in sorted(sorok):
    print(sor)
"""
SOLUTION = """
from datetime import datetime, timezone
from pathlib import Path

sorok = []
hibasak = []
for fajl in sorted(Path("kamerak").glob("*.log")):
    with open(fajl, encoding="utf-8") as f:
        for szam, sor in enumerate(f, start=1):
            mikor, koz, esemeny = sor.strip().partition(" ")
            try:
                t = datetime.fromisoformat(mikor)
                if t.tzinfo is None:
                    raise ValueError("hiányzik az eltolás")
            except ValueError:
                hibasak.append(f"Nem értelmezhető: {fajl.stem}, {szam}. sor")
                continue
            sorok.append((t.astimezone(timezone.utc), fajl.stem, szam, f"{mikor} {fajl.stem}: {esemeny}"))

for pillanat, kamera, szam, sor in sorted(sorok):
    print(sor)
for sor in hibasak:
    print(sor)
"""
WHY = """
Az első hiba: a program **szöveget** rendezett. Az ISO-alak betűrendje csak akkor időrend, ha minden sorban ugyanaz az eltolás áll. Itt az egyik kamera világidőben ír, ezért az ő sorai két (télen egy) órával előbbre kerültek. A rendezés alapja a pillanat, a kiírt szöveg maradhat az eredeti.

A második: az `except ValueError: pass` eltüntette, amit nem értett. Az őr éppen egy ilyen sort keresett. Az eltolás nélküli időpontra ráadásul semmi nem szólt: az beolvasható, csak éppen nem tudni, melyik pillanat.

Mindkét hiba hibaüzenet nélkül adott hihető listát. Az ilyet az fogja meg, ha egy olyan adaton próbálod ki a programot, amelynél tudod a helyes sorrendet.
"""
MISTAKES = [
    (
        "A sorrend megjavult, de az eltolás nélküli időpontot világidőnek vette. Ezt a naplóból nem lehet tudni, ezért ennek is a nem értelmezhetők között a helye.",
        """
from datetime import datetime, timezone
from pathlib import Path

sorok = []
hibasak = []
for fajl in sorted(Path("kamerak").glob("*.log")):
    with open(fajl, encoding="utf-8") as f:
        for szam, sor in enumerate(f, start=1):
            mikor, koz, esemeny = sor.strip().partition(" ")
            try:
                t = datetime.fromisoformat(mikor)
            except ValueError:
                hibasak.append(f"Nem értelmezhető: {fajl.stem}, {szam}. sor")
                continue
            if t.tzinfo is None:
                t = t.replace(tzinfo=timezone.utc)
            sorok.append((t.astimezone(timezone.utc), fajl.stem, szam, f"{mikor} {fajl.stem}: {esemeny}"))

for pillanat, kamera, szam, sor in sorted(sorok):
    print(sor)
for sor in hibasak:
    print(sor)
""",
    ),
    (
        "A hiányzó sorok megjelentek, de a rendezés alapja továbbra is a szöveg.",
        """
from datetime import datetime
from pathlib import Path

sorok = []
hibasak = []
for fajl in sorted(Path("kamerak").glob("*.log")):
    with open(fajl, encoding="utf-8") as f:
        for szam, sor in enumerate(f, start=1):
            mikor, koz, esemeny = sor.strip().partition(" ")
            try:
                t = datetime.fromisoformat(mikor)
                if t.tzinfo is None:
                    raise ValueError("hiányzik az eltolás")
            except ValueError:
                hibasak.append(f"Nem értelmezhető: {fajl.stem}, {szam}. sor")
                continue
            sorok.append(f"{mikor} {fajl.stem}: {esemeny}")

for sor in sorted(sorok):
    print(sor)
for sor in hibasak:
    print(sor)
""",
    ),
]


def make(rng):
    egyik, masik = rng.choice([("rámpa", "kapu"), ("polcok", "kapu"), ("rámpa", "iroda"), ("polcok", "iroda"), ("udvar", "iroda")])
    return {"egyik": egyik, "masik": masik, "nap": rng.randint(10, 28)}


def cases(rng, v):
    x, y = f"kamerak/{v['egyik']}.log", f"kamerak/{v['masik']}.log"
    z, day = "kamerak/ajtó.log", f"2026-06-{v['nap']}"
    m = rng.randint(10, 40)
    first = {
        y: [f"{day}T21:{m}:00+02:00 kinyílt a kapu", "-- újraindult --", f"{day}T21:{m + 9}:00+02:00 bezárult"],
        x: [f"{day}T19:{m + 5}:00Z mozgás", f"{day}T20:01:00Z csend"],
    }
    second = {
        x: [f"{day}T04:00:00Z mozgás", f"{day}T04:00:00Z fény"],
        y: [f"{day}T06:00:00+02:00 érkezés", f"{day}T05:59:00+02:00 csengő"],
        z: [f"{day}T06:00:00 nyitva", f"{day}T06:00:00+02:00 zárva"],
    }
    third = {x: [f"2026-01-{v['nap']}T22:{m}:00Z mozgás"], y: [f"2026-01-{v['nap']}T23:{m - 5}:00+01:00 zárás"], z: ["reggel nyitás"]}
    fourth = {x: ["2026-10-25T01:10:00Z mozgás"], y: ["2026-10-25T02:50:00+02:00 érkezés", "2026-10-25T02:05:00+01:00 távozás"]}
    out = []
    for given in (first, second, third, fourth):
        out.append({"files": {name: "\n".join(rows) + "\n" for name, rows in given.items()}})
    return out
