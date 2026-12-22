TITLE = "Körforgó konzultáció"
CHAPTER = "F1"
OBJECTIVES = "F1.o4"

TASK = """
A tanár vizsga előtt konzultációt tart. Hogy a rövid kérdésekre se kelljen sokat várni, mindenki legfeljebb **$kor perces** körökben kérdezhet: ha letelt az ideje, és még van kérdése, a sor végére áll.

Írj egy `vegez(igenyek, kor)` függvényt. Az `igenyek` (név, perc) párok listája, érkezési sorrendben. Az eredmény egy szótár: név → hányadik percben végzett. A kapott lista nem változhat meg.

A program végén írd ki az eredményt erre a sorra: `$igenyek`, **$kor** perces körökkel.
"""
SOLUTION = """
def vegez(igenyek, kor):
    sor = list(igenyek)
    eredmeny = {}
    perc = 0
    while sor:
        nev, hatra = sor.pop(0)
        most = min(kor, hatra)
        perc += most
        if hatra > most:
            sor.append((nev, hatra - most))
        else:
            eredmeny[nev] = perc
    return eredmeny


print(vegez($igenyek, $kor))
"""
WHY = """
Ez az operációs rendszer körbeforgó ütemezése, processzor helyett tanárral. A sor elejéről mindig egy ember kerül ki, és ha nem végzett, a **végére** áll vissza, a maradék idejével.

Aki a köre közben végez, az csak annyi időt használ el, amennyi kellett: ezért `min(kor, hatra)`.
"""
MISTAKES = [
    (
        "Mindenki egy darabban végigkérdezi az idejét, nincs körforgás.",
        """
def vegez(igenyek, kor):
    eredmeny = {}
    perc = 0
    for nev, hatra in igenyek:
        perc += hatra
        eredmeny[nev] = perc
    return eredmeny

print(vegez($igenyek, $kor))
""",
    ),
    (
        "A teljes kör ideje telik el akkor is, ha valaki előbb végez.",
        """
def vegez(igenyek, kor):
    sor = list(igenyek)
    eredmeny = {}
    perc = 0
    while sor:
        nev, hatra = sor.pop(0)
        perc += kor
        if hatra > kor:
            sor.append((nev, hatra - kor))
        else:
            eredmeny[nev] = perc
    return eredmeny

print(vegez($igenyek, $kor))
""",
    ),
    (
        "Az eredmény jó, de a kapott lista kiürül.",
        """
def vegez(igenyek, kor):
    eredmeny = {}
    perc = 0
    while igenyek:
        nev, hatra = igenyek.pop(0)
        most = min(kor, hatra)
        perc += most
        if hatra > most:
            igenyek.append((nev, hatra - most))
        else:
            eredmeny[nev] = perc
    return eredmeny

print(vegez($igenyek, $kor))
""",
    ),
]


def make(rng):
    names = rng.sample(["Anna", "Bence", "Csilla", "Dani", "Emma", "Feri"], 3)
    turn = rng.choice([4, 5, 6])
    needs = [turn * 2 + rng.randint(1, turn - 1), rng.randint(1, turn - 1), turn + rng.randint(1, turn - 1)]
    return {"igenyek": list(zip(names, needs, strict=True)), "kor": turn}


def cases(rng, v):
    q, turn = v["igenyek"], v["kor"]
    calls = [
        f"vegez({q}, {turn})",
        f"vegez({q[::-1]}, {turn})",
        f"vegez({q}, 100)",
        "vegez([], 5)",
        "vegez([('Gabi', 10)], 5)",
        f"(lambda sor: (vegez(sor, {turn}), sor))({q})",
    ]
    return [{"call": c} for c in calls]
