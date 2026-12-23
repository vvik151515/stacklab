TITLE = "Egy kirándulás három telefonja"
CHAPTER = "D3"
OBJECTIVES = "D3.o6 D3.o3"

TASK = """
Egy közös kirándulás üzeneteit több telefonról mentették ki. Az `uzenetek` mappában személyenként egy `.txt` fájl van, a fájl neve a küldő neve. Egy sor: időpont ISO-alakban, eltolással, utána `|` jel és az üzenet:

```text
2026-$honap-${nap}T10:05:00+02:00|Elindultunk
```

Volt, aki közben külföldön járt, ezért az eltolások nem egyformák. Írj programot, amely az összes üzenetet egyetlen beszélgetésként írja ki, időrendben, **budapesti** idő szerint:

```text
Kimaradt: $a.txt, 2. sor
$honap.$nap. 10:05 $a: Elindultunk
$honap.$nap. 10:07 $b: Várjatok meg!
```

- Azonos időpontnál a nevek betűrendje dönt; egy fájlon belül az eredeti sorrend marad.
- Ha egy sorban nincs `|` jel, nem időpont az eleje, vagy hiányzik az eltolás, a program ezt jelzi, és folytatja. Ezek a sorok a beszélgetés előtt jelennek meg, a fájlok név szerinti sorrendjében.
- Az üzenetben is lehet `|` jel. Üres sor nincs.
"""
SOLUTION = """
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

itt = ZoneInfo("Europe/Budapest")
uzenetek = []
for fajl in sorted(Path("uzenetek").glob("*.txt")):
    with open(fajl, encoding="utf-8") as f:
        for szam, sor in enumerate(f, start=1):
            mikor, jel, szoveg = sor.strip().partition("|")
            try:
                t = datetime.fromisoformat(mikor)
                if not jel or t.tzinfo is None:
                    raise ValueError("hiányos sor")
            except ValueError:
                print(f"Kimaradt: {fajl.name}, {szam}. sor")
                continue
            uzenetek.append((t.astimezone(timezone.utc), fajl.stem, szam, szoveg))

for mikor, nev, szam, szoveg in sorted(uzenetek):
    print(f"{mikor.astimezone(itt):%m.%d. %H:%M} {nev}: {szoveg}")
"""
WHY = """
A feladat két részre esik. Az első: minden sorból legyen egy pillanat, közös alapon. A második: rendezés és kiírás. A kettő között egy lista van, `(világidő, név, sorszám, üzenet)` négyesekkel. A rendezés ezeket balról jobbra hasonlítja össze, ezért a sorrend szabálya éppen a négyes felépítése: a sorszám tartja meg az egy fájlon belüli eredeti sorrendet.

Ami nem értelmezhető, az nem tűnik el, hanem névvel és sorszámmal jelenik meg. Egy beszélgetésnél egy hiányzó mondat megváltoztathatja a többi értelmét, ezért az olvasónak tudnia kell róla.
"""
MISTAKES = [
    (
        "A sorokat szövegként rendezte. Aki más időzónában járt, annak az üzenetei rossz helyre kerültek.",
        """
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

itt = ZoneInfo("Europe/Budapest")
uzenetek = []
for fajl in sorted(Path("uzenetek").glob("*.txt")):
    with open(fajl, encoding="utf-8") as f:
        for szam, sor in enumerate(f, start=1):
            mikor, jel, szoveg = sor.strip().partition("|")
            try:
                t = datetime.fromisoformat(mikor)
                if not jel or t.tzinfo is None:
                    raise ValueError("hiányos sor")
            except ValueError:
                print(f"Kimaradt: {fajl.name}, {szam}. sor")
                continue
            uzenetek.append((mikor, fajl.stem, szam, szoveg, t))

for mikor, nev, szam, szoveg, t in sorted(uzenetek):
    print(f"{t.astimezone(itt):%m.%d. %H:%M} {nev}: {szoveg}")
""",
    ),
    (
        "A hibás sorokat szó nélkül kihagyta. Aki elolvassa a beszélgetést, nem tudja, hogy hiányzik belőle valami.",
        """
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

itt = ZoneInfo("Europe/Budapest")
uzenetek = []
for fajl in sorted(Path("uzenetek").glob("*.txt")):
    with open(fajl, encoding="utf-8") as f:
        for szam, sor in enumerate(f, start=1):
            mikor, jel, szoveg = sor.strip().partition("|")
            try:
                t = datetime.fromisoformat(mikor)
            except ValueError:
                continue
            if jel and t.tzinfo is not None:
                uzenetek.append((t.astimezone(timezone.utc), fajl.stem, szam, szoveg))

for mikor, nev, szam, szoveg in sorted(uzenetek):
    print(f"{mikor.astimezone(itt):%m.%d. %H:%M} {nev}: {szoveg}")
""",
    ),
    (
        "A rendezés azonos percnél az üzenet szövegére is kiterjedt, ezért egy ember két gyors üzenete felcserélődhetett.",
        """
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

itt = ZoneInfo("Europe/Budapest")
uzenetek = []
for fajl in sorted(Path("uzenetek").glob("*.txt")):
    with open(fajl, encoding="utf-8") as f:
        for szam, sor in enumerate(f, start=1):
            mikor, jel, szoveg = sor.strip().partition("|")
            try:
                t = datetime.fromisoformat(mikor)
                if not jel or t.tzinfo is None:
                    raise ValueError("hiányos sor")
            except ValueError:
                print(f"Kimaradt: {fajl.name}, {szam}. sor")
                continue
            uzenetek.append((t.astimezone(timezone.utc), fajl.stem, szoveg))

for mikor, nev, szoveg in sorted(uzenetek):
    print(f"{mikor.astimezone(itt):%m.%d. %H:%M} {nev}: {szoveg}")
""",
    ),
]


def make(rng):
    a, b, c = sorted(rng.sample(["anna", "bence", "cili", "dani", "eszter", "gergő", "hanna", "kati"], 3))
    return {"a": a, "b": b, "c": c, "honap": f"0{rng.randint(5, 8)}", "nap": rng.randint(10, 28)}


def cases(rng, v):
    day = f"2026-{v['honap']}-{v['nap']}"
    a, b, c = (f"uzenetek/{v[k]}.txt" for k in "abc")
    first = {
        a: [f"{day}T10:05:00+02:00|Elindultunk", "(kép)", f"{day}T10:{rng.randint(20, 40)}:00+02:00|Hol vagy?"],
        b: [f"{day}T10:07:00+02:00|Várjatok meg!", f"{day}T09:15:00+01:00|Már a hajón ülök"],
    }
    second = {
        a: [f"{day}T12:00:00+02:00|Szép idő van", f"{day}T12:00:00+02:00|Mindjárt odaérünk"],
        b: [f"{day}T12:00:00|Itt esik", f"{day}T10:00:00Z|Itt is szép"],
        c: [f"{day}T19:{rng.randint(10, 59)}:00+09:00|Jó utat | puszi", "tegnap|Szia"],
    }
    third = {c: ["2026-03-29T00:59:00Z|még tél", "2026-03-29T03:00:00+02:00|már nyár", "2026-03-29T01:58:00+01:00|előtte"], a: [f"{day}T10:00:00+02:00"]}
    fourth = {b: [f"{day}T0{rng.randint(1, 5)}:30:00-07:00|Jó reggelt innen"], a: [f"{day}T09:{rng.randint(10, 50)}:00+02:00|Jó reggelt"]}
    out = []
    for given in (first, second, third, fourth):
        out.append({"files": {name: "\n".join(rows) + "\n" for name, rows in given.items()}})
    return out
