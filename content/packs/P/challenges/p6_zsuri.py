TITLE = "Ki nyerte a versenyt?"
CHAPTER = "P6"
OBJECTIVES = "P3.o2 P4.o2 P6.o4 P6.o5 P6.o6"

TASK = """
Egy $sport zsűrije minden versenyzőnek pontokat ad. A titkár soronként egy versenyzőt ír be: a nevét, egy kettőspontot, majd a pontokat szóközzel elválasztva. Mindenki legalább három pontot kap, de nem feltétlenül ugyanannyit. A beírást egy üres sor zárja.

Az elfogult pontozás ellen a legmagasabb és a legalacsonyabb pontból **egyet-egyet** kihúznak, a többit összeadják. Ha például kétszer szerepel a legmagasabb pont, az egyik megmarad.

A program írja ki a végeredményt, a legjobbal kezdve. Akik ugyanannyi pontot értek el, ugyanazt a helyezést kapják, névsorban; utánuk annyi helyezés kimarad, ahányan holtversenyben voltak. Két első után tehát a harmadik hely következik.
"""
SOLUTION = """
eredmenyek = []
sor = input("Versenyző: ").strip()
while sor != "":
    nev, pontok = sor.split(":")
    szamok = [int(p) for p in pontok.split()]
    osszeg = sum(szamok) - max(szamok) - min(szamok)
    eredmenyek.append((nev.strip(), osszeg))
    sor = input("Versenyző: ").strip()

eredmenyek.sort(key=lambda e: (-e[1], e[0]))

helyezes = 0
elozo = None
for sorszam, (nev, osszeg) in enumerate(eredmenyek, start=1):
    if osszeg != elozo:
        helyezes = sorszam
    print(f"{helyezes}. {nev} - {osszeg} pont")
    elozo = osszeg
"""
WHY = """
A sorrendet csak akkor lehet megmondani, amikor már mindenki eredménye ismert. Ezért két szakasz kell: előbb összegyűjtöd az eredményeket, és csak az üres sor után rendezel és írsz ki.

A két kihúzott ponthoz nem kell törölni semmit: az összegből kivonod a legnagyobbat és a legkisebbet. Így magától teljesül, hogy egyforma pontokból csak egy esik ki.

A holtversenynél a helyezés csak akkor változik, amikor az eredmény is más, mint az előző sorban. Ilyenkor a **sorszám** lesz az új helyezés, ezért marad ki magától a megfelelő számú hely.

**Miről ismerhető fel legközelebb?** Ha a válasz első sora függhet az utolsó bemenettől (rangsor, legjobb három, átlag feletti elemek), akkor mindent meg kell őrizni, amíg az adatok véget nem érnek. Ha viszont minden sor után tudod a választ, nem kell gyűjteni.
"""
HELP = [
    "Oldd meg a példát kézzel: ki mennyi pontot ér, és ki hányadik? Mikor írhatod le biztosan az első helyezett nevét: már az első sor után, vagy csak később? Mit kell addig megőrizned?",
    "Három rész: beolvasod a sorokat, és mindegyikből nevet és végső pontszámot készítesz; sorba rakod őket; kiírod a helyezésekkel. Az első kettőt ellenőrizd le egy kiírással, mielőtt a holtversennyel foglalkozol.",
    "Gyűjts `(név, összeg)` párokat egy listába. A sort a `split` bontja, az összegből a `max` és a `min` vonható ki. A rendezéshez kétrészes kulcs kell: `(-összeg, név)`. A kiírásnál jegyezd meg az előző összeget; a helyezés csak akkor változik, ha az új összeg más.",
]
MISTAKES = [
    (
        "A holtversenyben állók különböző helyezést kapnak.",
        """
e = []
sor = input().strip()
while sor != "":
    nev, pontok = sor.split(":")
    sz = [int(p) for p in pontok.split()]
    e.append((nev.strip(), sum(sz) - max(sz) - min(sz)))
    sor = input().strip()
e.sort(key=lambda x: (-x[1], x[0]))
for k, (nev, o) in enumerate(e, start=1):
    print(f"{k}. {nev} - {o} pont")
""",
    ),
    (
        "A holtverseny után nem marad ki helyezés.",
        """
e = []
sor = input().strip()
while sor != "":
    nev, pontok = sor.split(":")
    sz = [int(p) for p in pontok.split()]
    e.append((nev.strip(), sum(sz) - max(sz) - min(sz)))
    sor = input().strip()
e.sort(key=lambda x: (-x[1], x[0]))
h = 0
elozo = None
for nev, o in e:
    if o != elozo:
        h += 1
    print(f"{h}. {nev} - {o} pont")
    elozo = o
""",
    ),
    (
        "A legmagasabb és a legalacsonyabb pont minden előfordulása kiesik, nem csak egy-egy.",
        """
e = []
sor = input().strip()
while sor != "":
    nev, pontok = sor.split(":")
    sz = [int(p) for p in pontok.split()]
    e.append((nev.strip(), sum(p for p in sz if min(sz) < p < max(sz))))
    sor = input().strip()
e.sort(key=lambda x: (-x[1], x[0]))
h = 0
elozo = None
for k, (nev, o) in enumerate(e, start=1):
    if o != elozo:
        h = k
    print(f"{h}. {nev} - {o} pont")
    elozo = o
""",
    ),
    (
        "A pontok szövegként kerülnek összehasonlításra, így a 10 kisebbnek számít, mint a 9.",
        """
e = []
sor = input().strip()
while sor != "":
    nev, pontok = sor.split(":")
    sz = pontok.split()
    o = sum(int(p) for p in sz) - int(max(sz)) - int(min(sz))
    e.append((nev.strip(), o))
    sor = input().strip()
e.sort(key=lambda x: (-x[1], x[0]))
h = 0
elozo = None
for k, (nev, o) in enumerate(e, start=1):
    if o != elozo:
        h = k
    print(f"{h}. {nev} - {o} pont")
    elozo = o
""",
    ),
]

NAMES = ["Kiss Anna", "Nagy Béla", "Tóth Csilla", "Varga Dénes", "Molnár Emma", "Farkas Gergő", "Balogh Hanna"]


def make(rng):
    return {"sport": rng.choice(["műugróverseny", "tortasütő verseny", "szavalóverseny", "gördeszkaverseny"])}


def cases(rng, v):
    def line(name, middle, low, high):
        points = [low, *middle, high]
        rng.shuffle(points)
        return f"{name}: {' '.join(str(p) for p in points)}"

    a, b, c, d = rng.sample(NAMES, 4)
    x = rng.randint(6, 8)
    logs = [
        [line(a, [x, x - 1, x], 3, 9), line(b, [x, x, x], 5, 10), line(c, [x - 1, x, x], 4, 9), line(d, [4, 5, 4], 2, 7)],
        [line(a, [9, 9], 5, 9), line(b, [5, 8], 5, 9), line(c, [7, 7], 6, 8)],
        [line(a, [9, 8], 7, 10), line(b, [10, 9], 8, 10)],
        [line(a, [x], x, x)],
        [line(n, [x, 5], 1, 10) for n in (c, a, b)] + [line(d, [1, 2], 1, 10)],
    ]
    return [{"stdin": "\n".join([*log, ""]) + "\n"} for log in logs]
