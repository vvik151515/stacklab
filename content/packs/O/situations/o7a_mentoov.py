TITLE = "Vissza az utolsó jó állapotra"
CHAPTER = "O7a"
OBJECTIVES = "O7a.o4"

TASK = """
Egy regényíró Gitben tartja a fejezeteit. Rossz napja volt, és **mindent** az utolsó commit szerinti állapotra akar visszaállítani. Három szótár írja le a helyzetet (fájlnév → tartalom): a munkamappa, az előkészített állapot és az utolsó commit. Mindhárom ugyanazokat a fájlokat tartalmazza.

Írj egy `terv(munka, elokeszitett, utolso)` függvényt, amely egy párt ad vissza:

1. a szükséges parancsok listája. Fájlonként, ábécérendben: ha az előkészített tartalom eltér az utolsó committól, `git restore --staged <fájl>`; ezután ha a munkamappa eltér az utolsó committól, `git restore <fájl>`;
2. azoknak a fájloknak a listája ábécérendben, amelyekből a parancsok után **végleg elvész** valamilyen szöveg: olyan, amely most a munkamappában vagy az előkészített állapotban megvan, de az utolsó commitban nincs.

A program végén írd ki a tervet erre: `$munka`, `$elokeszitett`, `$utolso`
"""
SOLUTION = """
def terv(munka, elokeszitett, utolso):
    parancsok, elvesz = [], []
    for fajl in sorted(utolso):
        if elokeszitett[fajl] != utolso[fajl]:
            parancsok.append(f"git restore --staged {fajl}")
        if munka[fajl] != utolso[fajl]:
            parancsok.append(f"git restore {fajl}")
        if munka[fajl] != utolso[fajl] or elokeszitett[fajl] != utolso[fajl]:
            elvesz.append(fajl)
    return parancsok, elvesz


print(terv($munka, $elokeszitett, $utolso))
"""
WHY = """
A sorrend azért fontos, mert a `git restore fajl` az **előkészített** állapotot másolja a munkamappába. Ha előbb nem állítod vissza azt, a rossz szöveget kapod vissza.

Elveszni nem csak a munkamappából lehet. Ha a fájlt előkészítetted, aztán a lemezen visszaírtad a régire, a kettő közti változat csak az előkészített területen él, és a `--staged` azt is eldobja. Ha bármelyik szövegre szükség lehet, előbb commit, utána visszaállítás.
"""
MISTAKES = [
    (
        "A fájlt akkor is visszaállítja a munkamappában, ha ott már az utolsó commit tartalma van.",
        """
def terv(munka, elokeszitett, utolso):
    parancsok, elvesz = [], []
    for fajl in sorted(utolso):
        if elokeszitett[fajl] != utolso[fajl]:
            parancsok.append(f"git restore --staged {fajl}")
        if munka[fajl] != utolso[fajl] or elokeszitett[fajl] != utolso[fajl] :
            parancsok.append(f"git restore {fajl}")
        if munka[fajl] != utolso[fajl] or elokeszitett[fajl] != utolso[fajl]:
            elvesz.append(fajl)
    return parancsok, elvesz


print(terv($munka, $elokeszitett, $utolso))
""",
    ),
    (
        "Nem veszi észre, hogy a csak előkészített szöveg is elvész.",
        """
def terv(munka, elokeszitett, utolso):
    parancsok, elvesz = [], []
    for fajl in sorted(utolso):
        if elokeszitett[fajl] != utolso[fajl]:
            parancsok.append(f"git restore --staged {fajl}")
        if munka[fajl] != utolso[fajl]:
            parancsok.append(f"git restore {fajl}")
        if munka[fajl] != utolso[fajl] and True:
            elvesz.append(fajl)
    return parancsok, elvesz


print(terv($munka, $elokeszitett, $utolso))
""",
    ),
    (
        "A munkamappát az előkészített állapothoz hasonlítja, pedig a cél az utolsó commit.",
        """
def terv(munka, elokeszitett, utolso):
    parancsok, elvesz = [], []
    for fajl in sorted(utolso):
        if elokeszitett[fajl] != utolso[fajl]:
            parancsok.append(f"git restore --staged {fajl}")
        if munka[fajl] != elokeszitett[fajl]:
            parancsok.append(f"git restore {fajl}")
        if munka[fajl] != utolso[fajl] or elokeszitett[fajl] != utolso[fajl]:
            elvesz.append(fajl)
    return parancsok, elvesz


print(terv($munka, $elokeszitett, $utolso))
""",
    ),
]


def make(rng):
    names = rng.sample(["eleje.txt", "erdo.txt", "folyo.txt", "hegy.txt", "tenger.txt", "vege.txt"], 4)
    last = {n: "régi" for n in names}
    work, staged = dict(last), dict(last)
    work[names[0]] = "új"
    work[names[1]] = staged[names[1]] = "új"
    if rng.random() < 0.5:
        staged[names[2]] = "félig"
    else:
        work[names[2]], staged[names[2]] = "új", "félig"
    return {"munka": work, "elokeszitett": staged, "utolso": last}


def cases(rng, v):
    old = {"a": "1", "b": "1"}
    calls = [
        (v["munka"], v["elokeszitett"], v["utolso"]),
        (old, old, old),
        ({"b": "2", "a": "1"}, old, old),
        (old, {"a": "2", "b": "1"}, old),
        ({"a": "2", "b": "3"}, {"a": "2", "b": "2"}, old),
        ({}, {}, {}),
    ]
    return [{"call": f"terv({w!r}, {s!r}, {u!r})"} for w, s, u in calls]
