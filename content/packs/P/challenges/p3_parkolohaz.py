TITLE = "Mennyi lesz a parkolás?"
CHAPTER = "P3"
OBJECTIVES = "P1.o2 P1.o4 P2.o3 P3.o2 P3.o5"

TASK = """
Egy parkolóház automatája két időpontot kap, külön sorban: mikor hajtott be az autó, és mikor megy ki. Az időpont alakja `8:05` vagy `17:40`. Senki nem áll bent 24 óránál tovább, de éjszakára bent lehet maradni: ha a kijövetel korábbi időpont, mint a behajtás, akkor az már a következő nap.

A díjszabás:

- legfeljebb **$free percig** ingyenes;
- ha tovább marad, minden megkezdett óra **$fee Ft**, a behajtástól számolva;
- a díj soha nem több **$top Ft**-nál.

A program írja ki a bent töltött időt és a fizetendő összeget, a példában látható alakban.
"""
SOLUTION = """
be = input("Behajtás: ")
ki = input("Kijövetel: ")

kettospont = be.find(":")
be_perc = int(be[:kettospont]) * 60 + int(be[kettospont + 1:])
kettospont = ki.find(":")
ki_perc = int(ki[:kettospont]) * 60 + int(ki[kettospont + 1:])

ido = ki_perc - be_perc
if ido < 0:
    ido = ido + 24 * 60

if ido <= $free:
    dij = 0
else:
    megkezdett = (ido + 59) // 60
    dij = megkezdett * $fee
    if dij > $top:
        dij = $top

print(f"Parkolási idő: {ido // 60} óra {ido % 60} perc")
print(f"Fizetendő: {dij} Ft")
"""
WHY = """
A döntő lépés az, hogy mindkét időpont **egyetlen számmá** válik: hány perc telt el éjfél óta. Onnantól a különbség egy kivonás, az éjszakai eset pedig egyetlen javítás, mert a negatív eredményhez csak egy napot kell hozzáadni. Órával és perccel külön számolva mindkettő jóval nehezebb lenne.

A megkezdett órákhoz felfelé kell kerekíteni. A `(ido + 59) // 60` pontosan 60 percnél még egyet ad, 61 percnél már kettőt.

**Miről ismerhető fel legközelebb?** Ha az adat több részből áll (óra és perc, forint és fillér, méter és centi), és számolni kell vele, előbb váltsd át a legkisebb egységre. A végén, a kiíráshoz bontod vissza.
"""
HELP = [
    "Számold ki kézzel, papíron: mennyi idő telik el $a és $b között? Figyeld meg, milyen lépésekben csináltad. Volt-e olyan pont, ahol az óra és a perc külön kezelése zavart?",
    "Négy részre bontható. Az időpont szövegéből számot készítesz; kiszámolod az eltelt időt, éjfél után is; ebből meghatározod a díjat; végül kiírod a kettőt. Mindegyik részt ki tudod próbálni külön, egy `print` segítségével.",
    "Az időpontból legyen percek száma éjféltől: óra szorozva 60-nal, plusz perc. A kettőspont helyét a `find` adja meg, a két oldalát szeleteléssel veszed ki. Az eltelt időből a `//` és a `%` ad órát és percet, a díjhoz `if` kell; a szabályok sorrendje számít.",
]
MISTAKES = [
    (
        "Az éjszakára bent maradó autónál negatív idő jön ki, mert a következő nap nincs figyelembe véve.",
        """
be = input()
ki = input()
k = be.find(":")
b = int(be[:k]) * 60 + int(be[k + 1:])
k = ki.find(":")
e = int(ki[:k]) * 60 + int(ki[k + 1:])
ido = e - b
if ido <= $free:
    dij = 0
else:
    dij = (ido + 59) // 60 * $fee
    if dij > $top:
        dij = $top
print(f"Parkolási idő: {ido // 60} óra {ido % 60} perc")
print(f"Fizetendő: {dij} Ft")
""",
    ),
    (
        "A pontosan $free perc még ingyenes: a „legfeljebb” jele `<=`.",
        """
be = input()
ki = input()
k = be.find(":")
b = int(be[:k]) * 60 + int(be[k + 1:])
k = ki.find(":")
e = int(ki[:k]) * 60 + int(ki[k + 1:])
ido = e - b
if ido < 0:
    ido = ido + 1440
if ido < $free:
    dij = 0
else:
    dij = (ido + 59) // 60 * $fee
    if dij > $top:
        dij = $top
print(f"Parkolási idő: {ido // 60} óra {ido % 60} perc")
print(f"Fizetendő: {dij} Ft")
""",
    ),
    (
        "A pontosan egész óra után is számol még egy órát.",
        """
be = input()
ki = input()
k = be.find(":")
b = int(be[:k]) * 60 + int(be[k + 1:])
k = ki.find(":")
e = int(ki[:k]) * 60 + int(ki[k + 1:])
ido = e - b
if ido < 0:
    ido = ido + 1440
if ido <= $free:
    dij = 0
else:
    dij = (ido // 60 + 1) * $fee
    if dij > $top:
        dij = $top
print(f"Parkolási idő: {ido // 60} óra {ido % 60} perc")
print(f"Fizetendő: {dij} Ft")
""",
    ),
    (
        "Nincs figyelembe véve, hogy a díj legfeljebb $top Ft lehet.",
        """
be = input()
ki = input()
k = be.find(":")
b = int(be[:k]) * 60 + int(be[k + 1:])
k = ki.find(":")
e = int(ki[:k]) * 60 + int(ki[k + 1:])
ido = e - b
if ido < 0:
    ido = ido + 1440
if ido <= $free:
    dij = 0
else:
    dij = (ido + 59) // 60 * $fee
print(f"Parkolási idő: {ido // 60} óra {ido % 60} perc")
print(f"Fizetendő: {dij} Ft")
""",
    ),
]


def clock(minutes):
    return f"{minutes // 60 % 24}:{minutes % 60:02}"


def make(rng):
    fee = rng.choice([300, 400, 500, 600])
    start = rng.randint(7 * 60, 10 * 60)
    end = start + rng.randint(2, 3) * 60 + rng.randint(5, 50)
    return {"free": rng.choice([15, 20, 30]), "fee": fee, "top": fee * rng.randint(6, 8), "a": clock(start), "b": clock(end)}


def cases(rng, v):
    pairs = [(v["a"], v["b"])]
    late = rng.randint(21 * 60, 23 * 60)
    noon = rng.randint(11 * 60, 13 * 60)
    pairs += [(clock(late), clock(late + 200 + rng.randint(0, 30)))]
    pairs += [(clock(noon), clock(noon + m)) for m in (v["free"], v["free"] + 1, 120, 121, 0)]
    pairs += [("8:00", "19:30"), ("0:05", "23:55")]
    return [{"stdin": f"{a}\n{b}\n"} for a, b in pairs]
