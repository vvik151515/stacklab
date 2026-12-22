TITLE = "Könyvtári napló: mit olvasnak a legtöbben?"
CHAPTER = "P7"
OBJECTIVES = "P4.o2 P6.o4 P6.o6 P7.o3 P7.o5 P7.o6"

TASK = """
Egy iskolai könyvtár pultjánál minden kölcsönzés egy sor a naplóban: az olvasó neve, kettőspont, a könyv címe. A sorok időrendben követik egymást, a naplót egy üres sor zárja. Ugyanazt a könyvet ugyanaz az olvasó többször is kikölcsönözheti.

A könyvtáros arra kíváncsi, melyik könyvet **hány ember** olvassa. Aki háromszor vitte ki ugyanazt, az is egy olvasó.

A program írja ki az összes könyvet: elöl az, amelyiket a legtöbben olvasták, egyezésnél cím szerinti sorrendben. A lista után egy sor mondja meg, hányan kölcsönöztek összesen.
"""
SOLUTION = """
olvasok = {}
mindenki = set()

sor = input("Kölcsönzés: ").strip()
while sor != "":
    nev, cim = sor.split(":")
    nev = nev.strip()
    cim = cim.strip()
    if cim not in olvasok:
        olvasok[cim] = set()
    olvasok[cim].add(nev)
    mindenki.add(nev)
    sor = input("Kölcsönzés: ").strip()

for cim, nevek in sorted(olvasok.items(), key=lambda par: (-len(par[1]), par[0])):
    print(f"{len(nevek)} olvasó - {cim}")
print(f"Kölcsönzők száma: {len(mindenki)}")
"""
WHY = """
A „hány **különböző** ember” kérdés dönti el a szerkezetet. Egy egyszerű számláló a kölcsönzéseket számolná, és nem emlékezne arra, ki járt már itt. Könyvenként a nevek halmazát kell megőrizni: ugyanaz a név másodszor nem változtat rajta, a mérete pedig a válasz.

A kölcsönzők számát nem kaphatod meg a könyvek számainak összegéből, mert aki két könyvet is kivitt, az kétszer szerepelne. Ezért kell hozzá egy külön halmaz.

**Miről ismerhető fel legközelebb?** A „hány különböző”, „hányféle”, „hányan” kérdésnél az ismétlődés nem számít, ezért halmaz kell. A „hányszor” kérdésnél számít, ott számláló elég. A „könyvenként” szó mondja meg, mi a szótár kulcsa. Van egy másik feladat is ugyanilyen naplóval; ott más a kérdés, és más szerkezet kell hozzá.
"""
HELP = [
    "Nézd meg a példát: melyik könyv szerepel többször ugyanazzal a névvel? Ha csak egy számot írnál fel minden könyv mellé, honnan tudnád az új sornál, hogy ezt az olvasót már számoltad?",
    "Olvasás közben könyvenként gyűjtsd, kik vitték ki. A végén könyvenként megszámolod őket, sorba rakod a könyveket, és kiírod. A kölcsönzők száma külön kérdés, külön gyűjtéssel.",
    "Szótár kell, ahol a kulcs a cím, az érték pedig a nevek halmaza (`set`). Az első előfordulásnál üres halmazzal indul. A rendezés kulcsa `(-len(nevek), cím)`. Az összes névnek külön halmaz kell.",
]
MISTAKES = [
    (
        "A kölcsönzéseket számolja meg, nem az embereket: aki többször vitte ki ugyanazt, többször számít.",
        """
d = {}
m = set()
sor = input().strip()
while sor != "":
    nev, cim = sor.split(":")
    d[cim.strip()] = d.get(cim.strip(), 0) + 1
    m.add(nev.strip())
    sor = input().strip()
for cim, n in sorted(d.items(), key=lambda p: (-p[1], p[0])):
    print(f"{n} olvasó - {cim}")
print(f"Kölcsönzők száma: {len(m)}")
""",
    ),
    (
        "A kölcsönzők számánál összeadja a könyvek olvasóit, ezért aki több könyvet vitt ki, többször számít.",
        """
d = {}
sor = input().strip()
while sor != "":
    nev, cim = sor.split(":")
    d.setdefault(cim.strip(), set()).add(nev.strip())
    sor = input().strip()
for cim, n in sorted(d.items(), key=lambda p: (-len(p[1]), p[0])):
    print(f"{len(n)} olvasó - {cim}")
print(f"Kölcsönzők száma: {sum(len(n) for n in d.values())}")
""",
    ),
    (
        "Egyezésnél a naplóbeli sorrend marad, nem a cím szerinti.",
        """
d = {}
m = set()
sor = input().strip()
while sor != "":
    nev, cim = sor.split(":")
    d.setdefault(cim.strip(), set()).add(nev.strip())
    m.add(nev.strip())
    sor = input().strip()
for cim, n in sorted(d.items(), key=lambda p: -len(p[1])):
    print(f"{len(n)} olvasó - {cim}")
print(f"Kölcsönzők száma: {len(m)}")
""",
    ),
]

BOOKS = ["A Pál utcai fiúk", "Egri csillagok", "Légy jó mindhalálig", "Tüskevár", "Vuk", "Szent Péter esernyője"]
NAMES = ["Kiss Anna", "Nagy Béla", "Tóth Csilla", "Varga Dénes", "Molnár Emma"]


def make(rng):
    return {}


def cases(rng, v):
    a, b, c, d = rng.sample(NAMES, 4)
    first, x, y = sorted(rng.sample(BOOKS, 3))
    logs = [
        [(a, y), (b, x), (a, y), (c, x), (a, y), (b, first)],
        [(a, y), (b, y), (a, x), (b, x), (c, first)],
        [(a, x), (a, x), (a, x)],
        [(a, y), (a, x), (a, first)],
        [(d, x), (c, y), (d, x), (b, y), (a, y), (d, first), (d, x), (d, x)],
    ]
    return [{"stdin": "\n".join([*(f"{n}: {t}" for n, t in log), ""]) + "\n"} for log in logs]
