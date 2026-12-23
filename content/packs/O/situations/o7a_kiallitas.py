TITLE = "Mi kerül a kiállításra?"
CHAPTER = "O7a"
OBJECTIVES = "O7a.o1"

TASK = """
Egy képtár a kiállítás anyagát a Githez hasonló módon kezeli. Három szótár van, mindegyikben kép neve → változat:

- `mentett`: a legutóbb véglegesített összeállítás;
- `kijelolt`: ami a **következő** összeállításba kerül;
- `asztal`: ahogy a képek most állnak a műhelyben.

Írj egy `allapot(mentett, kijelolt, asztal)` függvényt. A képeken névsorban megy végig, és szövegek listáját adja vissza:

- `"<név>: új, nincs kijelölve"`: ott van az asztalon, de nincs kijelölve; ilyenkor erről a képről más sor nem kell;
- `"<név>: bekerül"`: a kijelölt változat eltér a mentettől, vagy a kijelölésből kikerült;
- `"<név>: azóta változott"`: az asztalon más van, mint a kijelöltek között, vagy már nincs ott.

Egy képről az utóbbi két sor egyszerre is szerepelhet, ebben a sorrendben. A program végén írd ki az eredményt ezekre: `$mentett`, `$kijelolt`, `$asztal`.
"""
SOLUTION = """
def allapot(mentett, kijelolt, asztal):
    sorok = []
    for nev in sorted(set(mentett) | set(kijelolt) | set(asztal)):
        if nev in asztal and nev not in kijelolt:
            sorok.append(f"{nev}: új, nincs kijelölve")
            continue
        if kijelolt.get(nev) != mentett.get(nev):
            sorok.append(f"{nev}: bekerül")
        if asztal.get(nev) != kijelolt.get(nev):
            sorok.append(f"{nev}: azóta változott")
    return sorok


print(allapot($mentett, $kijelolt, $asztal))
"""
WHY = """
Minden sor két hely összehasonlítása. A „bekerül” a kijelöltet veti össze a mentettel, az „azóta változott” az asztalt a kijelölttel. Ugyanez a `git status --short` két oszlopa.

A `get` a hiányzó képnél `None` értéket ad, így a „nincs ott” és a „más van ott” egyetlen feltétellel kezelhető.

A nevek mind a három szótárból jönnek. Ha csak az asztalon lévőket néznéd, az onnan eltűnt kép kimaradna, pedig éppen az a változás.
"""
MISTAKES = [
    (
        "Csak az asztalon lévő képeket nézi, ezért az eltűnteket nem veszi észre.",
        """
def allapot(mentett, kijelolt, asztal):
    sorok = []
    for nev in sorted(asztal):
        if nev in asztal and nev not in kijelolt:
            sorok.append(f"{nev}: új, nincs kijelölve")
            continue
        if kijelolt.get(nev) != mentett.get(nev):
            sorok.append(f"{nev}: bekerül")
        if asztal.get(nev) != kijelolt.get(nev):
            sorok.append(f"{nev}: azóta változott")
    return sorok


print(allapot($mentett, $kijelolt, $asztal))
""",
    ),
    (
        "Az asztalt a mentett összeállítással veti össze, nem a kijelölttel.",
        """
def allapot(mentett, kijelolt, asztal):
    sorok = []
    for nev in sorted(set(mentett) | set(kijelolt) | set(asztal)):
        if nev in asztal and nev not in kijelolt:
            sorok.append(f"{nev}: új, nincs kijelölve")
            continue
        if kijelolt.get(nev) != mentett.get(nev):
            sorok.append(f"{nev}: bekerül")
        if asztal.get(nev) != mentett.get(nev):
            sorok.append(f"{nev}: azóta változott")
    return sorok


print(allapot($mentett, $kijelolt, $asztal))
""",
    ),
    (
        "Egy képről legfeljebb egy sort ír, pedig kijelölés után is változhatott.",
        """
def allapot(mentett, kijelolt, asztal):
    sorok = []
    for nev in sorted(set(mentett) | set(kijelolt) | set(asztal)):
        if nev in asztal and nev not in kijelolt:
            sorok.append(f"{nev}: új, nincs kijelölve")
            continue
        if kijelolt.get(nev) != mentett.get(nev):
            sorok.append(f"{nev}: bekerül")
        elif asztal.get(nev) != kijelolt.get(nev):
            sorok.append(f"{nev}: azóta változott")
    return sorok


print(allapot($mentett, $kijelolt, $asztal))
""",
    ),
]

PICTURES = ["alma", "csend", "folyo", "hid", "kert", "vihar", "zene"]


def make(rng):
    a, b, c, d = rng.sample(PICTURES, 4)
    saved = {a: 1, b: rng.randint(1, 4)}
    chosen = {a: 2, b: saved[b], c: 1}
    table = {a: 3, b: saved[b] + rng.randint(0, 1), c: 1, d: rng.randint(1, 3)}
    return {"mentett": saved, "kijelolt": chosen, "asztal": table}


def cases(rng, v):
    groups = [
        (v["mentett"], v["kijelolt"], v["asztal"]),
        ({}, {}, {}),
        ({}, {}, {"hid": 1}),
        ({"hid": 1}, {"hid": 1}, {"hid": 1}),
        ({"hid": 1}, {"hid": 1}, {}),
        ({"hid": 1}, {}, {}),
        ({"hid": 1}, {"hid": 2}, {"hid": 1}),
        ({"hid": 1}, {}, {"hid": 1}),
    ]
    return [{"call": f"allapot({s!r}, {c!r}, {t!r})"} for s, c, t in groups]
