TITLE = "Házipénztár"
CHAPTER = "P9"
OBJECTIVES = "P9.o2 P9.o3"

TASK = """
Egy társasház pénztárkönyve a `penztar.txt` fájlban van, soronként `leírás;összeg` alakban. A bevétel pozitív, a kiadás negatív egész szám.

Számold ki az egyenleget, és a végén írd ki: `Egyenleg: $minta Ft`. Hibás a sor, ha nem két mezőből áll, vagy az összeg nem egész szám. Az ilyen sor maradjon ki, és jelenjen meg a sorszámával: `2. sor kimaradt: festék;kb. 9000`. Az üres sor nem hiba.
"""
SOLUTION = """
egyenleg = 0
with open("penztar.txt", encoding="utf-8") as f:
    for szam, sor in enumerate(f, start=1):
        sor = sor.strip()
        if not sor:
            continue
        try:
            leiras, osszeg = sor.split(";")
            egyenleg += int(osszeg)
        except ValueError:
            print(f"{szam}. sor kimaradt: {sor}")
print("Egyenleg:", egyenleg, "Ft")
"""
WHY = """
Egyetlen sor nélkül van még értelme az egyenlegnek, ezért a `try` a cikluson belül, egy sort vesz körül.

A kiadások negatív számok, és ezekre az `isdecimal` nemet mond. Az `int` pontosan azt dönti el, ami kell: átalakítható-e a szöveg egész számmá. A nem két mezős sornál a kicsomagolás ugyanolyan típusú kivételt ad, ezért egy ág elég.
"""
MISTAKES = [
    (
        "A kiadások kimaradnak: az `isdecimal` a negatív számot is hibásnak tartja, mert a mínuszjel nem számjegy.",
        """
egyenleg = 0
with open("penztar.txt", encoding="utf-8") as f:
    for szam, sor in enumerate(f, start=1):
        sor = sor.strip()
        if not sor:
            continue
        try:
            leiras, osszeg = sor.split(";")
            if not osszeg.isdecimal():
                raise ValueError
            egyenleg += int(osszeg)
        except ValueError:
            print(f"{szam}. sor kimaradt: {sor}")
print("Egyenleg:", egyenleg, "Ft")
""",
    ),
    (
        "Az első hibás sor után a többi sort már nem dolgozza fel. A `try` túl nagy darabot vesz körül: egy sort kellene.",
        """
egyenleg = 0
with open("penztar.txt", encoding="utf-8") as f:
    for szam, sor in enumerate(f, start=1):
        sor = sor.strip()
        if not sor:
            continue
        try:
            leiras, osszeg = sor.split(";")
            egyenleg += int(osszeg)
        except ValueError:
            print(f"{szam}. sor kimaradt: {sor}")
            break
print("Egyenleg:", egyenleg, "Ft")
""",
    ),
    (
        "A hibás sorok csendben maradnak ki. Aki az egyenleget olvassa, nem tudja meg, hogy hiányos.",
        """
egyenleg = 0
with open("penztar.txt", encoding="utf-8") as f:
    for szam, sor in enumerate(f, start=1):
        sor = sor.strip()
        if not sor:
            continue
        try:
            leiras, osszeg = sor.split(";")
            egyenleg += int(osszeg)
        except ValueError:
            pass
print("Egyenleg:", egyenleg, "Ft")
""",
    ),
    (
        "Az üres sort is hibának jelzi. Az üres sornál a kicsomagolás ugyanúgy elbukik, ezért azt előbb kell kihagyni.",
        """
egyenleg = 0
with open("penztar.txt", encoding="utf-8") as f:
    for szam, sor in enumerate(f, start=1):
        sor = sor.strip()
        try:
            leiras, osszeg = sor.split(";")
            egyenleg += int(osszeg)
        except ValueError:
            print(f"{szam}. sor kimaradt: {sor}")
print("Egyenleg:", egyenleg, "Ft")
""",
    ),
]


def make(rng):
    return {"minta": rng.randint(20, 90) * 500}


def cases(rng, v):
    cost = rng.randint(3, 15) * 500
    first = [f"közös költség;{v['minta'] + cost}", "festék;kb. 9000", "", f"villanykörte;-{cost}"]
    second = ["takarítás;-12000", "közös költség;8000"]
    third = ["zár", "kulcsmásolás;-1800;Ft", "", "", "befizetés; 5000 ", "lift;-", "befizetés;700"]
    fourth = [f"tétel {k};{rng.randint(-40, 60) * 100}" for k in range(5)]
    return [{"files": {"penztar.txt": "\n".join(rows) + "\n"}} for rows in (first, second, third, fourth)]
