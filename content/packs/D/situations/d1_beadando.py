TITLE = "Beadott projektek átvétele"
CHAPTER = "D1"
OBJECTIVES = "D1.o3"

TASK = """
Egy tanfolyamon mindenki egy projektmappát ad be. Mielőtt az oktató bármit elindítana, egy program megnézi, átvehető-e a mappa.

Írj egy `kifogasok(fajlok, leiras)` függvényt. A `fajlok` a projektmappában lévő fájlok listája, relatív útvonallal (például `"kvizjatek.py"`, `"regi/kvizjatek.py"`). A `leiras` a README sorainak listája. A függvény a kifogások listáját adja vissza, ebben a sorrendben:

1. `"nincs README.md"`, ha a projekt gyökerében nincs ilyen fájl;
2. `"nincs indítóparancs"`, ha a leírás egyik sora sem `python ` kezdetű; különben az **első** ilyen sor számít, és ha a benne megadott program nem szerepel a fájlok között: `"nincs ilyen program: <program>"`;
3. minden fájlra, amelynek a nevében vagy útvonalában szóköz van: `"szóköz: <útvonal>"`.

A program végén írd ki az eredményt ezekre a fájlokra: `$fajlok`, és erre a leírásra: `$leiras`
"""
SOLUTION = """
def kifogasok(fajlok, leiras):
    lista = []
    if "README.md" not in fajlok:
        lista.append("nincs README.md")
    parancsok = [sor for sor in leiras if sor.startswith("python ")]
    if not parancsok:
        lista.append("nincs indítóparancs")
    else:
        program = parancsok[0][len("python "):]
        if program not in fajlok:
            lista.append(f"nincs ilyen program: {program}")
    for fajl in fajlok:
        if " " in fajl:
            lista.append(f"szóköz: {fajl}")
    return lista


print(kifogasok($fajlok, $leiras))
"""
WHY = """
A program azt a három dolgot nézi, amin egy átadott projekt leggyakrabban elbukik: van-e leírás, a leírás **létező** programot indít-e, és nem fogja-e egy szóköz kettévágni a parancsot.

A második pont a legfontosabb. A leírás és a mappa külön-külön jó lehet, együtt mégsem: a program neve megváltozott, vagy almappába került, a leírás pedig a régi parancsot mutatja. Ezt csak a kettő összevetése veszi észre.

A `regi/README.md` nem elég: aki megnyitja a projektet, a gyökérben keresi a leírást. A listában való keresés (`in`) a teljes útvonalat hasonlítja, ezért ezt magától jól kezeli.
"""
MISTAKES = [
    (
        "Bármelyik mappában elfogadja a README.md fájlt, így a régi változaté is megfelel.",
        """
def kifogasok(fajlok, leiras):
    lista = []
    if not any(fajl.endswith("README.md") for fajl in fajlok):
        lista.append("nincs README.md")
    parancsok = [sor for sor in leiras if sor.startswith("python ")]
    if not parancsok:
        lista.append("nincs indítóparancs")
    else:
        program = parancsok[0][len("python "):]
        if program not in fajlok:
            lista.append(f"nincs ilyen program: {program}")
    for fajl in fajlok:
        if " " in fajl:
            lista.append(f"szóköz: {fajl}")
    return lista

print(kifogasok($fajlok, $leiras))
""",
    ),
    (
        "Megelégszik azzal, hogy van indítóparancs, és nem nézi meg, létezik-e a program.",
        """
def kifogasok(fajlok, leiras):
    lista = []
    if "README.md" not in fajlok:
        lista.append("nincs README.md")
    if not any(sor.startswith("python ") for sor in leiras):
        lista.append("nincs indítóparancs")
    for fajl in fajlok:
        if " " in fajl:
            lista.append(f"szóköz: {fajl}")
    return lista

print(kifogasok($fajlok, $leiras))
""",
    ),
    (
        "Az első kifogásnál megáll, pedig a beadónak az összesre szüksége van.",
        """
def kifogasok(fajlok, leiras):
    if "README.md" not in fajlok:
        return ["nincs README.md"]
    parancsok = [sor for sor in leiras if sor.startswith("python ")]
    if not parancsok:
        return ["nincs indítóparancs"]
    program = parancsok[0][len("python "):]
    if program not in fajlok:
        return [f"nincs ilyen program: {program}"]
    return [f"szóköz: {fajl}" for fajl in fajlok if " " in fajl]

print(kifogasok($fajlok, $leiras))
""",
    ),
]


def make(rng):
    name, old = rng.sample(["kviz", "etrend", "foci", "sakk", "raktar", "recept", "mozi", "futas"], 2)
    data = rng.choice(["adatok marcius.txt", "regi adatok.txt", "sajat lista.txt", "uj pontok.txt"])
    return {
        "fajlok": [f"{name}.py", "regi/README.md", data, f"regi/{old}.py"],
        "leiras": [f"# {name.capitalize()}", "Indítás:", f"python {old}.py"],
    }


def cases(rng, v):
    calls = [
        (v["fajlok"], v["leiras"]),
        (["a.py", "README.md"], ["# A", "python a.py"]),
        (["a.py", "README.md"], ["# A", "Indítsd el a python segítségével."]),
        (["src/a.py", "README.md"], ["python a.py", "python src/a.py"]),
        (["a b.py", "README.md", "c d/e.py"], ["python a b.py"]),
        ([], []),
    ]
    return [{"call": f"kifogasok({a!r}, {b!r})"} for a, b in calls]
