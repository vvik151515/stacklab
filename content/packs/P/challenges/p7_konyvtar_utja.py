TITLE = "Könyvtári napló: kitől kihez került?"
CHAPTER = "P7"
OBJECTIVES = "P3.o3 P4.o2 P6.o6 P7.o1 P7.o6"

TASK = """
Egy iskolai könyvtár pultjánál minden kölcsönzés egy sor a naplóban: az olvasó neve, kettőspont, a könyv címe. A sorok időrendben követik egymást, a naplót egy üres sor zárja. Ugyanazt a könyvet ugyanaz az olvasó többször is kikölcsönözheti.

Az egyik könyvből kiesett egy lap, és a könyvtáros tudni szeretné, **ki kinek adta tovább** a könyveket. Továbbadás az, amikor egy könyvet más visz ki, mint aki legutóbb nála volt. Ha ugyanaz az olvasó viszi ki újra, az nem továbbadás, és az első kölcsönzés sem az.

A program írja ki a továbbadásokat a napló sorrendjében, a végén pedig a számukat.
"""
SOLUTION = """
kinel = {}
atadasok = []

sor = input("Kölcsönzés: ").strip()
while sor != "":
    nev, cim = sor.split(":")
    nev = nev.strip()
    cim = cim.strip()
    if cim in kinel and kinel[cim] != nev:
        atadasok.append(f"{cim}: {kinel[cim]} után {nev}")
    kinel[cim] = nev
    sor = input("Kölcsönzés: ").strip()

for atadas in atadasok:
    print(atadas)
print(f"Továbbadások: {len(atadasok)}")
"""
WHY = """
Minden új sornál egyetlen dolgot kell tudni a múltból: kinél volt **ez a könyv** legutóbb. Ezért a szótár kulcsa a cím, az értéke pedig egyetlen név, amelyet minden kölcsönzés felülír. Az összes korábbi olvasó megőrzése felesleges, a nevek halmaza pedig nem is lenne elég, mert abból nem derül ki, ki volt az utolsó.

A sorrend is számít: előbb hasonlítasz, és csak utána írod felül. Fordítva mindig saját magával hasonlítanád össze az olvasót.

**Miről ismerhető fel legközelebb?** A „legutóbb”, „előző”, „változott-e” szavak azt jelzik, hogy dologként az utolsó állapotot kell megjegyezni. Ugyanez a gondolat jelzi, ha egy szerver állapota megváltozott, vagy ha egy csomag új helyre került. Van egy másik feladat ugyanilyen naplóval; hasonlítsd össze, miért kellett ott más szerkezet.
"""
HELP = [
    "Haladj végig a példán soronként. Amikor egy könyv másodszor kerül elő, mit kell visszakeresned a korábbi sorokból? Kell-e hozzá az összes korábbi olvasó?",
    "Soronként három lépés: szétválasztod a nevet és a címet; megnézed, kinél volt ez a könyv legutóbb, és ha másnál, feljegyzed a továbbadást; végül megjegyzed, hogy mostantól ennél az olvasónál van.",
    "Egy szótár elég: a kulcs a cím, az érték az utolsó olvasó neve. Az `in` mondja meg, volt-e már kikölcsönözve. Az összehasonlítás a felülírás elé kerüljön.",
]
MISTAKES = [
    (
        "Az újabb kölcsönzés nem írja felül a korábbit, ezért mindig az első olvasóval hasonlít.",
        """
k = {}
n = 0
sor = input().strip()
while sor != "":
    nev, cim = sor.split(":")
    nev = nev.strip()
    cim = cim.strip()
    if cim in k and k[cim] != nev:
        print(f"{cim}: {k[cim]} után {nev}")
        n += 1
    if cim not in k:
        k[cim] = nev
    sor = input().strip()
print(f"Továbbadások: {n}")
""",
    ),
    (
        "Az is továbbadásnak számít, amikor ugyanaz az olvasó viszi ki újra a könyvet.",
        """
k = {}
n = 0
sor = input().strip()
while sor != "":
    nev, cim = sor.split(":")
    nev = nev.strip()
    cim = cim.strip()
    if cim in k:
        print(f"{cim}: {k[cim]} után {nev}")
        n += 1
    k[cim] = nev
    sor = input().strip()
print(f"Továbbadások: {n}")
""",
    ),
    (
        "Csak a közvetlenül előző sort nézi, így nem veszi észre a továbbadást, ha közben más könyvet is kivittek.",
        """
e_nev = ""
e_cim = ""
n = 0
sor = input().strip()
while sor != "":
    nev, cim = sor.split(":")
    nev = nev.strip()
    cim = cim.strip()
    if cim == e_cim and nev != e_nev:
        print(f"{cim}: {e_nev} után {nev}")
        n += 1
    e_nev = nev
    e_cim = cim
    sor = input().strip()
print(f"Továbbadások: {n}")
""",
    ),
    (
        "Aki egyszer már olvasta a könyvet, annál a visszakerülés nem számít továbbadásnak.",
        """
k = {}
n = 0
sor = input().strip()
while sor != "":
    nev, cim = sor.split(":")
    nev = nev.strip()
    cim = cim.strip()
    regi = k.setdefault(cim, [])
    if regi and nev not in regi:
        print(f"{cim}: {regi[-1]} után {nev}")
        n += 1
    regi.append(nev)
    sor = input().strip()
print(f"Továbbadások: {n}")
""",
    ),
]

BOOKS = ["A Pál utcai fiúk", "Egri csillagok", "Légy jó mindhalálig", "Tüskevár", "Vuk", "Szent Péter esernyője"]
NAMES = ["Kiss Anna", "Nagy Béla", "Tóth Csilla", "Varga Dénes", "Molnár Emma"]


def make(rng):
    return {}


def cases(rng, v):
    a, b, c = rng.sample(NAMES, 3)
    x, y, z = rng.sample(BOOKS, 3)
    logs = [
        [(a, x), (b, y), (b, x), (b, x), (c, y), (a, z)],
        [(a, x), (b, x), (c, x)],
        [(a, x), (b, x), (a, x), (b, x)],
        [(a, x), (a, x), (a, y), (a, x)],
        [(c, z), (a, y), (b, z), (a, y), (c, y), (c, z)],
    ]
    return [{"stdin": "\n".join([*(f"{n}: {t}" for n, t in log), ""]) + "\n"} for log in logs]
