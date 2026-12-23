TITLE = "Ki viszi haza a képet?"
CHAPTER = "P8"
OBJECTIVES = "P8.o1 P8.o2"

TASK = """
Egy jótékonysági árverésen a liciteket papírról gépelték be a `licitek.txt` fájlba, soronként `név;összeg` alakban, érkezési sorrendben. A gépelés közben hibák is kerültek bele.

Írd ki a nyertest és a legmagasabb összeget: `Nyertes: Kata $minta`. Ha többen ajánlották ugyanannyit, az nyer, aki **előbb** ajánlotta. Az üres sor nem hiba. Ha egy sor nem két mezőből áll, vagy az összeg nem egész szám, a feldolgozás közben írd ki: `3. sor érvénytelen: Kata;sok`, ahol a sorszám a fájl sorát jelenti. Ha nincs érvényes licit, ez legyen a végén: `Nyertes: senki 0`.
"""
SOLUTION = """
legjobb = 0
nyertes = "senki"
with open("licitek.txt", encoding="utf-8") as f:
    for szam, sor in enumerate(f, start=1):
        sor = sor.strip()
        if not sor:
            continue
        reszek = sor.split(";")
        if len(reszek) != 2 or not reszek[1].isdecimal():
            print(f"{szam}. sor érvénytelen: {sor}")
            continue
        if int(reszek[1]) > legjobb:
            legjobb = int(reszek[1])
            nyertes = reszek[0]
print("Nyertes:", nyertes, legjobb)
"""
WHY = """
A feladat két ismert dolog egymás mellett: „az eddigi legjobb” minta és a hibás sorok kezelése. Előbb mindig el kell dönteni, érvényes-e a sor, és csak az érvényes juthat el az összehasonlításig.

Az egyezésnél az első nyer, ezért `>` kell, nem `>=`. A sorszámot az `enumerate` adja, a kihagyott üres sorokkal együtt, mert a javító a szerkesztőjében ezt a számot keresi.
"""
MISTAKES = [
    (
        "Egyezésnél az utolsó ajánlattevő nyer, pedig az elsőnek kellene. A `>=` az egyenlő ajánlatnál is cserél.",
        """
legjobb = 0
nyertes = "senki"
with open("licitek.txt", encoding="utf-8") as f:
    for szam, sor in enumerate(f, start=1):
        sor = sor.strip()
        if not sor:
            continue
        reszek = sor.split(";")
        if len(reszek) != 2 or not reszek[1].isdecimal():
            print(f"{szam}. sor érvénytelen: {sor}")
            continue
        if int(reszek[1]) >= legjobb:
            legjobb = int(reszek[1])
            nyertes = reszek[0]
print("Nyertes:", nyertes, legjobb)
""",
    ),
    (
        "A sorszám elcsúszik: az üres sorokat nem számolja.",
        """
legjobb = 0
nyertes = "senki"
with open("licitek.txt", encoding="utf-8") as f:
    szam = 0
    for sor in f:
        sor = sor.strip()
        if not sor:
            continue
        szam += 1
        reszek = sor.split(";")
        if len(reszek) != 2 or not reszek[1].isdecimal():
            print(f"{szam}. sor érvénytelen: {sor}")
            continue
        if int(reszek[1]) > legjobb:
            legjobb = int(reszek[1])
            nyertes = reszek[0]
print("Nyertes:", nyertes, legjobb)
""",
    ),
    (
        "Az összegeket szövegként hasonlítja össze, így a 900 nagyobb, mint az 1200.",
        """
legjobb = "0"
nyertes = "senki"
with open("licitek.txt", encoding="utf-8") as f:
    for szam, sor in enumerate(f, start=1):
        sor = sor.strip()
        if not sor:
            continue
        reszek = sor.split(";")
        if len(reszek) != 2 or not reszek[1].isdecimal():
            print(f"{szam}. sor érvénytelen: {sor}")
            continue
        if reszek[1] > legjobb:
            legjobb = reszek[1]
            nyertes = reszek[0]
print("Nyertes:", nyertes, legjobb)
""",
    ),
    (
        "Az üres sort is hibásnak jelzi.",
        """
legjobb = 0
nyertes = "senki"
with open("licitek.txt", encoding="utf-8") as f:
    for szam, sor in enumerate(f, start=1):
        sor = sor.strip()
        reszek = sor.split(";")
        if len(reszek) != 2 or not reszek[1].isdecimal():
            print(f"{szam}. sor érvénytelen: {sor}")
            continue
        if int(reszek[1]) > legjobb:
            legjobb = int(reszek[1])
            nyertes = reszek[0]
print("Nyertes:", nyertes, legjobb)
""",
    ),
]


def make(rng):
    return {"minta": rng.randint(20, 90) * 100}


def cases(rng, v):
    top = v["minta"]
    names = rng.sample(["Kata", "Ágnes", "Zoltán", "Dóri", "Imre", "Noémi"], 6)
    first = [
        f"{names[0]};{top - 300}",
        "",
        f"{names[1]};sok",
        f"{names[2]};{top}",
        f"{names[3]};{top}",
        names[4],
        f"{names[5]};900",
    ]
    second = [f"{names[0]};1200", f"{names[1]};900", "", "", f"{names[2]};50;Ft"]
    third = ["", f"{names[3]};-500", f"{names[4]};"]
    fourth = [f"{names[k]};{rng.randint(1, 30) * 100}" for k in range(6)]
    return [{"files": {"licitek.txt": "\n".join(rows) + "\n"}} for rows in (first, second, third, fourth)]
