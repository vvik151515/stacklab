TITLE = "A sportpálya pénztára"
CHAPTER = "K4"
OBJECTIVES = "P4.o2 P5.o4 P6.o3 P7.o3 K4.o2"

TASK = """
Egy sportpálya pénztárosa eddig fejben számolt. A program a nap eseményeit olvassa soronként, üres sorig. A csapatnevek egyetlen szóból állnak, az összegek egész forintok.

- `ar 4000`: **innentől** ennyi egy óra. Az első sor mindig ilyen.
- `szabaly 3 10`: **innentől** a legalább 3 órás foglalás 10%-kal olcsóbb. Új `szabaly` sor a régi helyére lép. Amíg nem volt ilyen sor, nincs kedvezmény.
- `foglal Kék 2`: a csapat két órát foglal, és azonnal fizet. Kiírás: `Kék: 8000 Ft`. Egy csapat többször is foglalhat.
- `lemond Kék`: a csapat **legutóbbi** még élő foglalása megszűnik, és visszakapja, **amit azért fizetett**. Kiírás: `Kék: -8000 Ft`, vagy ha nincs élő foglalása: `Kék: nincs foglalás`.

Az üres sor után `Bevétel: 12000 Ft` jön, utána soronként azok a csapatok, amelyeknek maradt foglalásuk, az összes órájukkal: `Kék: 5 óra`. A legtöbb óra áll elöl, egyezésnél a név szerinti sorrend számít. Az árak százzal oszthatók, tehát a kedvezményes ár is egész szám.

A mai nap első két sora: `ar $price` és `foglal $team 2`.
"""
SOLUTION = """
def fizetendo(orak, oraar, hatar, szazalek):
    teljes = orak * oraar
    if orak >= hatar:
        return teljes * (100 - szazalek) // 100
    return teljes


oraar = 0
hatar = 0
szazalek = 0
bevetel = 0
foglalasok = {}

sor = input("Esemény: ")
while sor != "":
    szavak = sor.split()
    print()
    if szavak[0] == "ar":
        oraar = int(szavak[1])
    elif szavak[0] == "szabaly":
        hatar = int(szavak[1])
        szazalek = int(szavak[2])
    elif szavak[0] == "foglal":
        csapat = szavak[1]
        orak = int(szavak[2])
        osszeg = fizetendo(orak, oraar, hatar, szazalek)
        foglalasok.setdefault(csapat, []).append((orak, osszeg))
        bevetel += osszeg
        print(f"{csapat}: {osszeg} Ft")
    elif szavak[0] == "lemond":
        csapat = szavak[1]
        if foglalasok.get(csapat):
            orak, osszeg = foglalasok[csapat].pop()
            bevetel -= osszeg
            print(f"{csapat}: -{osszeg} Ft")
        else:
            print(f"{csapat}: nincs foglalás")
    sor = input("Esemény: ")

print()
print(f"Bevétel: {bevetel} Ft")
osszes = [(sum(orak for orak, osszeg in lista), csapat) for csapat, lista in foglalasok.items() if lista]
for orak, csapat in sorted(osszes, key=lambda par: (-par[0], par[1])):
    print(f"{csapat}: {orak} óra")
"""
WHY = """
A feladat kulcsa egyetlen szó: **innentől**. Az ár és a szabály menet közben változik, a visszajáró összeg viszont a foglalás pillanatához tartozik. Lemondáskor ezt már nem lehet kiszámolni, mert a program csak a mostani árat ismeri. Ezért minden foglalás mellé el kell tenni, **mennyit fizettek érte**.

A „legutóbbi” egy veremre utal: a csapat foglalásai egy listában vannak, az `append` a végére tesz, a `pop` onnan vesz el. Lemondás után a lista üres is lehet; az ilyen csapat a végén nem jelenik meg.

A díj számítása külön függvény. A pénztáros holnap új szabályt kérhet, és akkor csak ezt az egy helyet kell átírni.

**Miről ismerhető fel legközelebb?** Ha a szabályok időben változnak, kérdezd meg minden adatnál: később a **mostani** érték kell, vagy az **akkori**? Az akkorit el kell tárolni. Számlánál, naplónál, mérésnél szinte mindig az akkori kell.
"""
HELP = [
    "Játszd végig papíron ezt a négy sort: `ar 4000`, `foglal Kék 2`, `ar 5000`, `lemond Kék`. Mennyit kap vissza a Kék csapat? Honnan tudja ezt a program a negyedik sornál?",
    "Csapatonként egy lista kell a foglalásokból. Egy foglaláshoz két adat tartozik: hány óra, és mennyit fizettek érte. A díj számítását írd meg külön függvénynek, és próbáld ki néhány számmal, mielőtt a parancsokkal foglalkozol.",
    "A foglalások szerkezete: `{csapat: [(óra, fizetett), …]}`. Foglaláskor `append`, lemondáskor `pop`, és a bevételből a kivett összeg jön le. A végén csak a nem üres listák számítanak, az óráik összege szerint csökkenő sorrendben (`key`: a mínusz óraszám, majd a név).",
]
_READ = """
def dij(o, a, h, p):
    return o * a * (100 - p) // 100 if o >= h else o * a
a = h = p = be = 0
f = {}
s = input()
while s != "":
    w = s.split()
    if w[0] == "ar":
        a = int(w[1])
    elif w[0] == "szabaly":
        h, p = int(w[1]), int(w[2])
    elif w[0] == "foglal":
        o = int(w[2])
        x = dij(o, a, h, p)
        f.setdefault(w[1], []).append((o, x))
        be += x
        print(f"{w[1]}: {x} Ft")
    elif f.get(w[1]):
        o, x = f[w[1]].pop()
        be -= x
        print(f"{w[1]}: -{x} Ft")
    else:
        print(f"{w[1]}: nincs foglalás")
    s = input()
print(f"Bevétel: {be} Ft")
t = [(sum(o for o, x in l), n) for n, l in f.items() if l]
for o, n in sorted(t, key=lambda q: (-q[0], q[1])):
    print(f"{n}: {o} óra")
"""
MISTAKES = [
    (
        "Lemondáskor a mostani árral számolja újra a visszajáró összeget, nem azt adja vissza, amit akkor fizettek.",
        _READ.replace("        be -= x\n", "        x = dij(o, a, h, p)\n        be -= x\n"),
    ),
    (
        "A legrégebbi foglalást mondja le, nem a legutóbbit.",
        _READ.replace(".pop()", ".pop(0)"),
    ),
    (
        "A kedvezmény csak a határ fölött jár, a pontosan annyi órás foglalásnál nem.",
        _READ.replace("if o >= h", "if o > h"),
    ),
    (
        "Az a csapat is megjelenik a végén, amelynek már nem maradt foglalása.",
        _READ.replace(" for n, l in f.items() if l]", " for n, l in f.items()]"),
    ),
]


def make(rng):
    return {"price": rng.randrange(2500, 6000, 100), "team": rng.choice(["Kék", "Piros", "Zöld", "Sárga", "Fehér"])}


def cases(rng, v):
    p, t = v["price"], v["team"]
    days = [
        [f"ar {p}", f"foglal {t} 2", f"ar {p + 1000}", f"lemond {t}", f"lemond {t}"],
        [f"ar {p}", f"foglal {t} 3", "szabaly 3 10", f"foglal {t} 3", "foglal Lila 2", "foglal Lila 4"],
        ["ar 4000", "szabaly 2 25", "foglal A 2", "szabaly 5 50", "foglal A 4", "foglal A 5", "lemond A", "lemond A", "lemond A"],
        ["ar 2000", "foglal B 1", "ar 3000", "foglal B 4", "foglal C 5", "foglal A 5", "lemond B", "lemond D"],
        ["ar 1000"],
        ["ar 5000", "foglal A 1", "foglal A 2", "foglal B 3", "lemond A", "foglal A 6", "lemond B"],
    ]
    return [{"stdin": "\n".join([*day, "", ""])} for day in days]
