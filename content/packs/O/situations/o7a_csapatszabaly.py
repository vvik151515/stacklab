TITLE = "A csapat commitszabályai"
CHAPTER = "O7a"
OBJECTIVES = "O7a.o2"

TASK = """
Egy játékfejlesztő csapat megállapodott, milyen commitot fogad el. Írj egy `kifogasok(uzenet, fajlok)` függvényt, amely a kifogások listáját adja, ebben a sorrendben:

- `"semmitmondó üzenet"`: az üzenet két szónál rövidebb;
- `"több téma"`: a fájlok egynél több főmappából valók (a főmappa az útvonal első része; a gyökérben lévő fájlok együtt számítanak egynek);
- `"nem ide való: <útvonal>"`: a fájl neve `.log` végű, vagy pontosan `$titok`; fájlonként egy kifogás, a kapott sorrendben.

A rendben lévő commitnál a lista üres. A program végén írd ki, mit talál ennél: `$uzenet`, `$fajlok`.
"""
SOLUTION = """
def kifogasok(uzenet, fajlok):
    lista = []
    if len(uzenet.split()) < 2:
        lista.append("semmitmondó üzenet")
    fomappak = {ut.split("/")[0] if "/" in ut else "" for ut in fajlok}
    if len(fomappak) > 1:
        lista.append("több téma")
    for ut in fajlok:
        nev = ut.split("/")[-1]
        if nev.endswith(".log") or nev == "$titok":
            lista.append(f"nem ide való: {ut}")
    return lista


print(kifogasok("$uzenet", $fajlok))
"""
WHY = """
A főmappák **halmaza** azonnal megmondja, hány téma van: a halmazban minden mappa egyszer szerepel. A gyökérben lévő fájlnak nincs mappája, ezért ezek közös jelet kapnak, különben minden ilyen fájl külön témának látszana.

A gépi szabály csak a legdurvább hibákat fogja meg. Azt, hogy az üzenet **igaz-e**, a különbséget olvasva lehet eldönteni.
"""
MISTAKES = [
    (
        "A gyökérben lévő fájlokat külön-külön témának nézi.",
        """
def kifogasok(uzenet, fajlok):
    lista = []
    if len(uzenet.split()) < 2:
        lista.append("semmitmondó üzenet")
    fomappak = {ut.split("/")[0] for ut in fajlok}
    if len(fomappak) > 1:
        lista.append("több téma")
    for ut in fajlok:
        nev = ut.split("/")[-1]
        if nev.endswith(".log") or nev == "$titok":
            lista.append(f"nem ide való: {ut}")
    return lista


print(kifogasok("$uzenet", $fajlok))
""",
    ),
    (
        "A titkos fájlt csak a gyökérben veszi észre, mappában nem.",
        """
def kifogasok(uzenet, fajlok):
    lista = []
    if len(uzenet.split()) < 2:
        lista.append("semmitmondó üzenet")
    fomappak = {ut.split("/")[0] if "/" in ut else "" for ut in fajlok}
    if len(fomappak) > 1:
        lista.append("több téma")
    for ut in fajlok:
        nev = ut.split("/")[-1]
        if nev.endswith(".log") or ut == "$titok":
            lista.append(f"nem ide való: {ut}")
    return lista


print(kifogasok("$uzenet", $fajlok))
""",
    ),
    (
        "Az üzenet betűit számolja a szavai helyett.",
        """
def kifogasok(uzenet, fajlok):
    lista = []
    if len(uzenet) < 2:
        lista.append("semmitmondó üzenet")
    fomappak = {ut.split("/")[0] if "/" in ut else "" for ut in fajlok}
    if len(fomappak) > 1:
        lista.append("több téma")
    for ut in fajlok:
        nev = ut.split("/")[-1]
        if nev.endswith(".log") or nev == "$titok":
            lista.append(f"nem ide való: {ut}")
    return lista


print(kifogasok("$uzenet", $fajlok))
""",
    ),
]


def make(rng):
    secret = rng.choice(["jelszo.txt", "kulcs.txt", "token.txt"])
    files = ["README.md", "main.py", rng.choice(["palyak/erdo.txt", "hangok/ugras.txt", "kepek/hos.txt"]), f"adat/{secret}", "futas.log"]
    return {"titok": secret, "uzenet": rng.choice(["javítás", "kész", "módosítás", "Új pálya"]), "fajlok": rng.sample(files, 4)}


def cases(rng, v):
    secret = v["titok"]
    calls = [
        (v["uzenet"], v["fajlok"]),
        ("Új pálya", ["palyak/a.txt", "palyak/b.txt"]),
        ("Rövidebb leírás", ["README.md", "main.py"]),
        ("  javítás ", ["main.py"]),
        ("Hang az ugráshoz", ["hangok/a.txt", "main.py"]),
        ("Kulcs a szerverhez", [f"adat/{secret}", "adat/naplo.log", f"adat/regi_{secret}"]),
        ("", [secret]),
    ]
    return [{"call": f"kifogasok({m!r}, {f!r})"} for m, f in calls]
