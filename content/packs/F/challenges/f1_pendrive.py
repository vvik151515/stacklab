TITLE = "Mi fér még rá?"
CHAPTER = "F1"
OBJECTIVES = "P2.o4 P3.o2 P4.o2 P6.o6 F1.o3"

TASK = """
Egy családi eseményről sok fájl gyűlt össze, és egyetlen adathordozóra kell másolni belőlük, amennyi felfér. A program első sora a szabad hely, például `$room`. Utána soronként egy fájl jön: a neve, pontosvessző, a mérete. A felsorolást egy üres sor zárja.

A méretek több gépről származnak, ezért vegyesen `MB`, `GB`, `MiB` és `GiB` egységben szerepelnek, tizedesvesszővel vagy tizedesponttal. A szám és az egység között mindig egy szóköz van.

A másolás a felsorolás sorrendjében halad. Ha egy fájl már nem fér fel, kimarad, de a későbbi, kisebbek még felférhetnek. Az is felfér, ami pontosan kitölti a maradó helyet.

A program minden fájlról írja ki, mi lett vele, a végén pedig a szabadon maradt helyet MB-ban, egy tizedesjegyre.
"""
SOLUTION = """
EGYSEG = {"MB": 1000**2, "GB": 1000**3, "MiB": 1024**2, "GiB": 1024**3}


def bajtok(meret):
    szam, egyseg = meret.split()
    return round(float(szam.replace(",", ".")) * EGYSEG[egyseg])


szabad = bajtok(input("Szabad hely: "))
sor = input("Fájl: ").strip()
while sor != "":
    nev, meret = sor.split(";")
    if bajtok(meret) <= szabad:
        szabad -= bajtok(meret)
        print(f"FELFÉR {nev}")
    else:
        print(f"KIMARAD {nev}")
    sor = input("Fájl: ").strip()

print(f"Szabad hely: {szabad / 1000**2:.1f} MB")
"""
WHY = """
Négyféle egységben megadott méretet nem lehet közvetlenül összehasonlítani, ezért minden méret **bájttá** alakul, rögtön a beolvasás után. Onnantól csak egész számok kivonása és összehasonlítása marad, és a kiírás vált vissza MB-ra. Az átváltás kétszer is kell (a szabad helyhez és a fájlokhoz), ezért érdemes függvénybe tenni.

Az egység és a szorzója összetartozik, ezért szótárban van a helye. Négy `if` is működne, de egy új egység ott új ágat, itt csak egy új párt jelent.

A döntéshez elég a pillanatnyi szabad hely, tehát a fájlokat nem kell összegyűjteni: minden sor után azonnal megvan a válasz.

**Miről ismerhető fel legközelebb?** Ha ugyanaz a mennyiség többféle mértékegységben érkezik, a határon (beolvasáskor) alakítsd közös egységre, és belül csak azzal dolgozz. Ugyanez a teendő időzónákkal, pénznemekkel és hőmérsékletekkel is.
"""
HELP = [
    "Hasonlítsd össze kézzel: melyik nagyobb, 1 GiB vagy 1050 MB? Milyen közös egységben tudtad eldönteni? Mit kell tudnod az eddigi másolásokról, amikor egy új fájl jön?",
    "Két rész: egy méret szövegéből szám készül közös egységben; aztán a fájlokon sorban haladva mindegyikről eldöntöd, felfér-e, és ha igen, csökkented a helyet. Az elsőt próbáld ki külön, mind a négy egységgel.",
    "Írj függvényt, amely a `1,4 GB` alakú szövegből bájtot ad: `split`, `replace`, `float`, és egy szótár az egységek szorzóival (`MB` 1000**2, `MiB` 1024**2). A ciklusban egyetlen szám kell: a szabad hely.",
]
MISTAKES = [
    (
        "A `MiB` és a `GiB` is ezres váltóval számol, pedig ezek 1024 többszörösei.",
        """
E = {"MB": 1000**2, "GB": 1000**3, "MiB": 1000**2, "GiB": 1000**3}
def b(m):
    s, e = m.split()
    return round(float(s.replace(",", ".")) * E[e])
h = b(input())
sor = input().strip()
while sor != "":
    n, m = sor.split(";")
    if b(m) <= h:
        h -= b(m)
        print(f"FELFÉR {n}")
    else:
        print(f"KIMARAD {n}")
    sor = input().strip()
print(f"Szabad hely: {h / 1000**2:.1f} MB")
""",
    ),
    (
        "Az első kimaradó fájl után a kisebbeket sem másolja, pedig azok még felférnének.",
        """
E = {"MB": 1000**2, "GB": 1000**3, "MiB": 1024**2, "GiB": 1024**3}
def b(m):
    s, e = m.split()
    return round(float(s.replace(",", ".")) * E[e])
h = b(input())
tele = False
sor = input().strip()
while sor != "":
    n, m = sor.split(";")
    if b(m) <= h and not tele:
        h -= b(m)
        print(f"FELFÉR {n}")
    else:
        tele = True
        print(f"KIMARAD {n}")
    sor = input().strip()
print(f"Szabad hely: {h / 1000**2:.1f} MB")
""",
    ),
    (
        "A pontosan beférő fájl kimarad: a feltételbe `<=` kell.",
        """
E = {"MB": 1000**2, "GB": 1000**3, "MiB": 1024**2, "GiB": 1024**3}
def b(m):
    s, e = m.split()
    return round(float(s.replace(",", ".")) * E[e])
h = b(input())
sor = input().strip()
while sor != "":
    n, m = sor.split(";")
    if b(m) < h:
        h -= b(m)
        print(f"FELFÉR {n}")
    else:
        print(f"KIMARAD {n}")
    sor = input().strip()
print(f"Szabad hely: {h / 1000**2:.1f} MB")
""",
    ),
    (
        "A szabad hely nem csökken a másolások után, ezért minden fájl a teljes helyhez mérődik.",
        """
E = {"MB": 1000**2, "GB": 1000**3, "MiB": 1024**2, "GiB": 1024**3}
def b(m):
    s, e = m.split()
    return round(float(s.replace(",", ".")) * E[e])
h = b(input())
sor = input().strip()
while sor != "":
    n, m = sor.split(";")
    if b(m) <= h:
        print(f"FELFÉR {n}")
    else:
        print(f"KIMARAD {n}")
    sor = input().strip()
print(f"Szabad hely: {h / 1000**2:.1f} MB")
""",
    ),
]


def make(rng):
    return {"room": f"{rng.randint(4, 9)} GB"}


def cases(rng, v):
    n = int(v["room"].split()[0])
    part = rng.randint(2, 8)
    logs = [
        [v["room"], f"tanc.mp4;{n - 2},{part} GB", f"beszed.mp4;{rng.randint(850, 950)} MiB", "teljes.mp4;1.5 GiB", "kepek.zip;112,5 MB"],
        ["2 GB", "a.mp4;1.5 GB", "b.mp4;500 MB", "c.jpg;1 MB"],
        ["1 GiB", "a.mp4;1 GB", "b.mp4;70 MiB", "c.mp4;70 MB"],
        [f"{part} GB", "nagy.mp4;20 GiB", "kicsi.jpg;0,4 MB"],
        ["1000 MB", "a.mp4;1 GiB", "b.mp4;1 GB"],
        [f"{n}.5 GiB"],
    ]
    return [{"stdin": "\n".join([*log, ""]) + "\n"} for log in logs]
