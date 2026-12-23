TITLE = "Jól mondta a csevegő?"
CHAPTER = "M1"
OBJECTIVES = "M1.o4"

TASK = """
Egy város honlapján csevegőprogram válaszol a nyitvatartási kérdésekre. Mindig udvarias, mindig magabiztos, és néha téved. Mielőtt a válasz kikerül, a benne lévő állítást össze kell vetni a hivatalos listával.

Írj egy `itelet(lista, allitas)` függvényt. A `lista` szótár: hely → {nap: nyitvatartás}. Az `allitas` egy sor, benne a hely, a nap és a nyitvatartás pontosvesszővel elválasztva: `"Könyvtár; szombat; 9-13"`. A részek körül lehet szóköz; a helyet és a napot kis- és nagybetűtől függetlenül kell felismerni. A listában minden kisbetűs. Az eredmény:

- `"igaz"`, ha a listában pontosan ez áll;
- `"hamis"`, ha a listában más nyitvatartás áll erre a napra;
- `"nincs adat"`, ha a hely vagy a nap nem szerepel a listában.

A program végén írd ki az ítéletet erre: lista `$lista`, állítás `$allitas`.
"""
SOLUTION = """
def itelet(lista, allitas):
    hely, nap, ido = [resz.strip().lower() for resz in allitas.split(";")]
    napok = lista.get(hely, {})
    if nap not in napok:
        return "nincs adat"
    return "igaz" if napok[nap] == ido else "hamis"


print(itelet($lista, "$allitas"))
"""
WHY = """
A csevegő szövegéből nem derül ki, igaz-e: a jó és a rossz válasz egyformán folyékony. Ezért egy másik lépés dönt, egy olyan adat alapján, amelyet nem a csevegő írt.

A három válasz közül a `nincs adat` a legkönnyebben elfelejtett. Ha a lista nem ismeri a helyet, abból nem következik, hogy az állítás hamis; csak az, hogy ebből a forrásból nem dönthető el. A két esetnek más a folytatása: a hamisat ki kell javítani, a másiknak utána kell nézni.
"""
MISTAKES = [
    (
        "Ami nincs a listában, azt hamisnak mondja.",
        """
def itelet(lista, allitas):
    hely, nap, ido = [resz.strip().lower() for resz in allitas.split(";")]
    return "igaz" if lista.get(hely, {}).get(nap) == ido else "hamis"

print(itelet($lista, "$allitas"))
""",
    ),
    (
        "Csak azt nézi, van-e valahol ilyen nyitvatartás, a napot nem.",
        """
def itelet(lista, allitas):
    hely, nap, ido = [resz.strip().lower() for resz in allitas.split(";")]
    if hely not in lista or nap not in lista[hely]:
        return "nincs adat"
    return "igaz" if ido in lista[hely].values() else "hamis"

print(itelet($lista, "$allitas"))
""",
    ),
]

HELYEK = ["könyvtár", "múzeum", "uszoda", "piac", "hivatal", "levéltár"]
NAPOK = ["hétfő", "kedd", "szerda", "csütörtök", "péntek", "szombat"]


def make(rng):
    hely, masik = rng.sample(HELYEK, 2)
    nap, mas_nap, harmadik = rng.sample(NAPOK, 3)
    lista = {hely: {nap: f"{rng.randint(7, 9)}-{rng.randint(12, 14)}", mas_nap: "10-18"}, masik: {harmadik: "8-16"}}
    kerdezett = rng.choice([nap, harmadik])
    return {"lista": lista, "allitas": f"{hely.capitalize()}; {kerdezett}; 10-18"}


def cases(rng, v):
    lista = {"könyvtár": {"szombat": "9-13", "péntek": "9-19"}, "uszoda": {"szombat": "6-20"}}
    groups = [
        (v["lista"], v["allitas"]),
        (lista, "Könyvtár; szombat; 9-13"),
        (lista, "KÖNYVTÁR ;Szombat;9-19 "),
        (lista, "könyvtár; vasárnap; 9-13"),
        (lista, "strand; szombat; 9-13"),
        (lista, " uszoda;szombat;6-20"),
    ]
    return [{"call": f"itelet({', '.join(repr(arg) for arg in args)})"} for args in groups]
