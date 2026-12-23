TITLE = "Osztálykirándulás: szavazás több urnával"
CHAPTER = "P8"
OBJECTIVES = "P8.o3 P8.o4 P8.o6"

TASK = """
Az iskola a kirándulás céljáról szavaz. Három helyszín közül lehet választani: `$a`, `$b`, `$c`. Minden folyosón külön urna volt, a szavazatokat urnánként egy fájlba gépelték az `urnak` mappában (például `urnak/a1.txt`), soronként egyet.

- Az üres sor nem számít. Bármi más, ami nem a három név egyike, érvénytelen szavazat.
- A képernyőn urnánként egy sor jelenjen meg, fájlnév szerint rendezve: `a1: 2 érvénytelen`.
- Az `eredmeny.txt` fájlba helyszínenként egy sor kerüljön, a legtöbb szavazattal kezdve, egyezésnél ábécérendben: `$a: 12`. Amelyikre senki nem szavazott, kimarad. Az utolsó sor az összes érvénytelen szavazat: `érvénytelen: 3`.
- A mappában nemcsak `.txt` fájl lehet; a többihez ne nyúlj. Az `eredmeny.txt` egy korábbi számlálásból is ottmaradhatott; csak a mostani eredmény legyen benne.
"""
SOLUTION = """
from pathlib import Path


def szamol(sorok, szavazatok):
    ervenytelen = 0
    for sor in sorok:
        jelolt = sor.strip()
        if jelolt in ("$a", "$b", "$c"):
            szavazatok[jelolt] = szavazatok.get(jelolt, 0) + 1
        elif jelolt:
            ervenytelen += 1
    return ervenytelen


szavazatok = {}
ervenytelen = 0
for ut in sorted(Path("urnak").glob("*.txt")):
    with open(ut, encoding="utf-8") as f:
        rossz = szamol(f, szavazatok)
    print(f"{ut.stem}: {rossz} érvénytelen")
    ervenytelen += rossz

with open("eredmeny.txt", "w", encoding="utf-8") as f:
    for jelolt, db in sorted(szavazatok.items(), key=lambda par: (-par[1], par[0])):
        print(f"{jelolt}: {db}", file=f)
    print(f"érvénytelen: {ervenytelen}", file=f)
"""
WHY = """
Három rész van: a fájlok kiválasztása mintával, egy urna megszámolása és az eredmény kiírása. A számláló függvény a gyűjtőt paraméterként kapja, mert több urna szavazatai kerülnek ugyanoda; urnánként csak az érvénytelenek száma új.

Az eredmény mindig a teljes állapot, ezért `"w"` a jó mód. A két futás után egy eredménynek kell lennie, nem kettőnek.
"""
MISTAKES = [
    (
        'Az eredményfájl urnánként újra megnyílik `"w"` módban, vagy a gyűjtő urnánként újraindul, ezért csak az utolsó urna látszik.',
        """
from pathlib import Path


def szamol(sorok, szavazatok):
    ervenytelen = 0
    for sor in sorok:
        jelolt = sor.strip()
        if jelolt in ("$a", "$b", "$c"):
            szavazatok[jelolt] = szavazatok.get(jelolt, 0) + 1
        elif jelolt:
            ervenytelen += 1
    return ervenytelen


szavazatok = {}
ervenytelen = 0
for ut in sorted(Path("urnak").glob("*.txt")):
    szavazatok = {}
    with open(ut, encoding="utf-8") as f:
        rossz = szamol(f, szavazatok)
    print(f"{ut.stem}: {rossz} érvénytelen")
    ervenytelen += rossz

with open("eredmeny.txt", "w", encoding="utf-8") as f:
    for jelolt, db in sorted(szavazatok.items(), key=lambda par: (-par[1], par[0])):
        print(f"{jelolt}: {db}", file=f)
    print(f"érvénytelen: {ervenytelen}", file=f)
""",
    ),
    (
        'A korábbi számlálás is benne marad az eredményben: az `"a"` mód a végére ír.',
        """
from pathlib import Path


def szamol(sorok, szavazatok):
    ervenytelen = 0
    for sor in sorok:
        jelolt = sor.strip()
        if jelolt in ("$a", "$b", "$c"):
            szavazatok[jelolt] = szavazatok.get(jelolt, 0) + 1
        elif jelolt:
            ervenytelen += 1
    return ervenytelen


szavazatok = {}
ervenytelen = 0
for ut in sorted(Path("urnak").glob("*.txt")):
    with open(ut, encoding="utf-8") as f:
        rossz = szamol(f, szavazatok)
    print(f"{ut.stem}: {rossz} érvénytelen")
    ervenytelen += rossz

with open("eredmeny.txt", "a", encoding="utf-8") as f:
    for jelolt, db in sorted(szavazatok.items(), key=lambda par: (-par[1], par[0])):
        print(f"{jelolt}: {db}", file=f)
    print(f"érvénytelen: {ervenytelen}", file=f)
""",
    ),
    (
        "A mappa minden fájlját megszámolja, a jegyzetet is.",
        """
from pathlib import Path


def szamol(sorok, szavazatok):
    ervenytelen = 0
    for sor in sorok:
        jelolt = sor.strip()
        if jelolt in ("$a", "$b", "$c"):
            szavazatok[jelolt] = szavazatok.get(jelolt, 0) + 1
        elif jelolt:
            ervenytelen += 1
    return ervenytelen


szavazatok = {}
ervenytelen = 0
for ut in sorted(Path("urnak").iterdir()):
    with open(ut, encoding="utf-8") as f:
        rossz = szamol(f, szavazatok)
    print(f"{ut.stem}: {rossz} érvénytelen")
    ervenytelen += rossz

with open("eredmeny.txt", "w", encoding="utf-8") as f:
    for jelolt, db in sorted(szavazatok.items(), key=lambda par: (-par[1], par[0])):
        print(f"{jelolt}: {db}", file=f)
    print(f"érvénytelen: {ervenytelen}", file=f)
""",
    ),
    (
        "Az üres sorokat is érvénytelen szavazatnak veszi.",
        """
from pathlib import Path


def szamol(sorok, szavazatok):
    ervenytelen = 0
    for sor in sorok:
        jelolt = sor.strip()
        if jelolt in ("$a", "$b", "$c"):
            szavazatok[jelolt] = szavazatok.get(jelolt, 0) + 1
        else:
            ervenytelen += 1
    return ervenytelen


szavazatok = {}
ervenytelen = 0
for ut in sorted(Path("urnak").glob("*.txt")):
    with open(ut, encoding="utf-8") as f:
        rossz = szamol(f, szavazatok)
    print(f"{ut.stem}: {rossz} érvénytelen")
    ervenytelen += rossz

with open("eredmeny.txt", "w", encoding="utf-8") as f:
    for jelolt, db in sorted(szavazatok.items(), key=lambda par: (-par[1], par[0])):
        print(f"{jelolt}: {db}", file=f)
    print(f"érvénytelen: {ervenytelen}", file=f)
""",
    ),
]


def make(rng):
    a, b, c = rng.sample(["Eger", "Tihany", "Pécs", "Aggtelek", "Szeged", "Bugac"], 3)
    return {"a": a, "b": b, "c": c}


def cases(rng, v):
    places = [v["a"], v["b"], v["c"]]

    def urn(votes, junk):
        rows = [rng.choice(places) for _ in range(votes)] + junk
        rng.shuffle(rows)
        return "\n".join(rows) + "\n"

    old = "régi eredmény: 99\n"
    return [
        {"files": {"urnak/a1.txt": urn(7, ["", "Hawaii"]), "urnak/b2.txt": urn(6, ["", ""]), "eredmeny.txt": old}},
        {
            "files": {
                "urnak/c1.txt": urn(4, ["mindegy", "nem tudom"]),
                "urnak/a2.txt": urn(5, []),
                "urnak/jegyzet.md": "A c1 urnát később hozták.\n",
            }
        },
        {"files": {"urnak/a1.txt": f"{places[2]}\n{places[0]}\n", "urnak/a3.txt": f"\n{places[1]}\n"}},
        {"files": {"urnak/a1.txt": "Hold\n\n"}},
    ]
