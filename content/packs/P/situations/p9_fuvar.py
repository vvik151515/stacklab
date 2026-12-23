TITLE = "Minden cím hibás?"
CHAPTER = "P9"
OBJECTIVES = "P9.o2"
KIND = "debug"

TASK = """
Egy futárcég programja a `cimek.txt` alapján számol díjat, soronként `név;város;kg` adatokból. Reggel óta minden sorra azt írja, hogy `Hibás sor`, pedig a sorok nagy része jó.

Javítsd ki a programot, és tedd pontosabbá a hibakezelését:

- a díj a város alapdíja és kilónként $kilo Ft;
- ha a város nincs a díjak között, az alapdíj $tavoli Ft; ez nem hiba;
- `Hibás sor: …` csak akkor jelenjen meg, ha a sor nem három mezőből áll, vagy a kg nem egész szám.
"""
STARTER = """
dijak = {"Győr": $gyor, "Pécs": $pecs, "Eger": $eger}
with open("cimek.txt", encoding="utf-8") as f:
    for sor in f:
        try:
            nev, varos, kg = sor.strip().split(";")
            dij = dijk[varos] + int(kg) * $kilo
            print(f"{nev}: {dij} Ft")
        except Exception:
            print("Hibás sor:", sor.strip())
"""
SOLUTION = """
dijak = {"Győr": $gyor, "Pécs": $pecs, "Eger": $eger}
with open("cimek.txt", encoding="utf-8") as f:
    for sor in f:
        try:
            nev, varos, kg = sor.strip().split(";")
            kilo = int(kg)
        except ValueError:
            print("Hibás sor:", sor.strip())
            continue
        dij = dijak.get(varos, $tavoli) + kilo * $kilo
        print(f"{nev}: {dij} Ft")
"""
WHY = """
Az `except Exception` három különböző dolgot mosott össze: az elírt `dijk` nevet (programozási hiba), az ismeretlen várost (rendes eset, saját válasszal) és a rossz sort (várható baj).

Ha az ágat `ValueError` típusra szűkíted, a program rögtön megmutatja az elírást. Utána derül ki, hogy az ismeretlen város `KeyError` kivételt ad. Erre a `get` alapértéke a legegyszerűbb válasz, de egy külön `except KeyError:` ág is jó. A `try` blokkban csak az maradjon, ami a sor formájától függ.
"""
MISTAKES = [
    (
        "Az ismeretlen várost is hibás sornak veszi. Erre a leírás más választ kér: a távoli alapdíjat.",
        """
dijak = {"Győr": $gyor, "Pécs": $pecs, "Eger": $eger}
with open("cimek.txt", encoding="utf-8") as f:
    for sor in f:
        try:
            nev, varos, kg = sor.strip().split(";")
            kilo = int(kg)
        except ValueError:
            print("Hibás sor:", sor.strip())
            continue
        if varos not in dijak:
            print("Hibás sor:", sor.strip())
            continue
        dij = dijak[varos] + kilo * $kilo
        print(f"{nev}: {dij} Ft")
""",
    ),
    (
        "A hibás kilogrammot nem jelzi, hanem nullának veszi. Így a csomag ingyen utazik, és senki nem tud róla.",
        """
dijak = {"Győr": $gyor, "Pécs": $pecs, "Eger": $eger}
with open("cimek.txt", encoding="utf-8") as f:
    for sor in f:
        try:
            nev, varos, kg = sor.strip().split(";")
            kilo = int(kg) if kg.isdecimal() else 0
        except ValueError:
            print("Hibás sor:", sor.strip())
            continue
        dij = dijak.get(varos, $tavoli) + kilo * $kilo
        print(f"{nev}: {dij} Ft")
""",
    ),
    (
        "Az első hibás sornál befejezi a munkát, a többi cím nem kap díjat.",
        """
dijak = {"Győr": $gyor, "Pécs": $pecs, "Eger": $eger}
with open("cimek.txt", encoding="utf-8") as f:
    for sor in f:
        try:
            nev, varos, kg = sor.strip().split(";")
            kilo = int(kg)
        except ValueError:
            print("Hibás sor:", sor.strip())
            break
        dij = dijak.get(varos, $tavoli) + kilo * $kilo
        print(f"{nev}: {dij} Ft")
""",
    ),
]


def make(rng):
    gyor, pecs, eger = rng.sample(range(900, 2400, 100), 3)
    return {
        "gyor": gyor,
        "pecs": pecs,
        "eger": eger,
        "tavoli": rng.randint(26, 39) * 100,
        "kilo": rng.randint(3, 12) * 10,
    }


def cases(rng, v):
    n = [rng.randint(1, 20) for _ in range(6)]
    first = [f"Anna;Győr;{n[0]}", f"Béla;Szeged;{n[1]}", "Cili;Pécs", f"Dóra;Eger;{n[2]}"]
    second = [f"Ede;Pécs;{n[3]}", "Fanni;Győr;sok", "Gábor;Vác;x"]
    third = ["Hanna;Eger;0", "Imre", f"Juli;Pécs;{n[4]};törékeny", f"Kati;;{n[5]}"]
    fourth = [
        f"{name};{rng.choice(['Győr', 'Pécs', 'Eger', 'Baja'])};{rng.randint(1, 30)}"
        for name in ("Lili", "Misi", "Nóra")
    ]
    return [{"files": {"cimek.txt": "\n".join(rows) + "\n"}} for rows in (first, second, third, fourth)]
