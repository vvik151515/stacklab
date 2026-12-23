TITLE = "Csak nálam működik"
CHAPTER = "K4"
OBJECTIVES = "K4.o4"

TASK = """
Egy kincskereső játékot adsz át egy barátodnak: ő csak azt kapja meg, ami **commitolva** van. Átadás előtt megnézed a `git status --short` kimenetét. Minden sora két jel, egy szóköz, aztán a fájl neve. A `??` új, még soha nem commitolt fájl; bármi más jel azt jelenti, hogy a fájl módosult a legutóbbi commit óta.

Írj egy `kimarad(allapot, kell)` függvényt. Az `allapot` a kimenet sorainak listája, a `kell` a játék indításához szükséges fájlok neve. Az eredmény párok listája a `kell` sorrendjében, csak az érintett fájlokról: `(név, "nincs a repóban")` vagy `(név, "a régi változata van benne")`.

A program végén írd ki az eredményt erre: `$allapot`, `$kell`
"""
SOLUTION = """
def kimarad(allapot, kell):
    jelek = {}
    for sor in allapot:
        jelek[sor[3:]] = sor[:2]
    lista = []
    for nev in kell:
        if nev not in jelek:
            continue
        if jelek[nev] == "??":
            lista.append((nev, "nincs a repóban"))
        else:
            lista.append((nev, "a régi változata van benne"))
    return lista


print(kimarad($allapot, $kell))
"""
WHY = """
Ami a te mappádban ott van, az a barátodnál csak akkor lesz ott, ha commitoltad. Ezért az átadás első lépése az üres `git status`.

Ami nem szerepel a `git status` kimenetében, az rendben van: a commitolt változat egyezik a mappában lévővel. Ami szerepel, de a játékhoz nem kell, az nem akadály.

A név a sor 4. karakterétől indul. Szóköznél vágni hiba volna: a ` M terkep.py` szóközzel kezdődik, és a fájlnévben is lehet szóköz.
"""
MISTAKES = [
    (
        "A szóköznél vág, ezért a szóközt tartalmazó fájlnevet nem ismeri fel.",
        """
def kimarad(allapot, kell):
    jelek = {}
    for sor in allapot:
        jelek[sor.split()[1]] = sor.split()[0]
    lista = []
    for nev in kell:
        if nev not in jelek:
            continue
        if jelek[nev] == "??":
            lista.append((nev, "nincs a repóban"))
        else:
            lista.append((nev, "a régi változata van benne"))
    return lista


print(kimarad($allapot, $kell))
""",
    ),
    (
        "Az állapot minden fájlját felsorolja, azt is, amelyik nem kell a játékhoz.",
        """
def kimarad(allapot, kell):
    jelek = {}
    for sor in allapot:
        jelek[sor[3:]] = sor[:2]
    lista = []
    for nev in jelek:
        if jelek[nev] == "??":
            lista.append((nev, "nincs a repóban"))
        else:
            lista.append((nev, "a régi változata van benne"))
    return lista


print(kimarad($allapot, $kell))
""",
    ),
    (
        "Minden fájlra azt írja, hogy nincs a repóban.",
        """
def kimarad(allapot, kell):
    jelek = {}
    for sor in allapot:
        jelek[sor[3:]] = sor[:2]
    lista = []
    for nev in kell:
        if nev not in jelek:
            continue
        if jelek[nev] == "??":
            lista.append((nev, "nincs a repóban"))
        else:
            lista.append((nev, "nincs a repóban"))
    return lista


print(kimarad($allapot, $kell))
""",
    ),
]

FILES = ["terkep.py", "kincs lista.txt", "jatek.py", "hangok.py", "szabaly.txt"]


def make(rng):
    names = rng.sample(FILES, 5)
    if "kincs lista.txt" not in names[:2]:
        names.remove("kincs lista.txt")
        names.insert(rng.randint(0, 1), "kincs lista.txt")
    status = [f"?? {names[0]}", f" M {names[1]}", "?? jegyzet.txt"]
    needed = names[:3]
    rng.shuffle(status)
    rng.shuffle(needed)
    return {"allapot": status, "kell": needed}


def cases(rng, v):
    groups = [
        (v["allapot"], v["kell"]),
        ([], ["a.py"]),
        (["?? a.py"], []),
        (["M  a.py", "?? b c.txt", " M d.py"], ["d.py", "b c.txt", "a.py", "e.py"]),
        (["?? z.py"], ["a.py"]),
    ]
    return [{"call": f"kimarad({status!r}, {needed!r})"} for status, needed in groups]
