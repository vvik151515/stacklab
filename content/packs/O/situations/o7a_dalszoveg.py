TITLE = "Ki írta ezt a sort?"
CHAPTER = "O7a"
OBJECTIVES = "O7a.o3"

TASK = """
Egy együttes a dalszövegeit közösen írja, és minden változatot megőriz. Az `elozmeny` párok listája, a **legrégebbi elöl**: ki mentette, és a dal sorai akkor.

Írj egy `kie(elozmeny, sor)` függvényt: ki tette be azt a sort, amely a mostani szövegben szerepel? Ha a sort közben kivették, majd valaki visszatette, az számít, aki **visszatette**. Ha az utolsó változatban nincs ilyen sor, az eredmény `None`.

A program végén írd ki, kié ez a sor: `"$sor"`. Az előzmény: `$elozmeny`
"""
SOLUTION = """
def kie(elozmeny, sor):
    jelenlegi = None
    volt = False
    for szerzo, sorok in elozmeny:
        van = sor in sorok
        if van and not volt:
            jelenlegi = szerzo
        volt = van
    return jelenlegi if volt else None


print(kie($elozmeny, "$sor"))
"""
WHY = """
Egy commit teljes pillanatkép, ezért abból, hogy egy sor benne van, még nem derül ki, ki írta: lehet, hogy évek óta ott áll. Azt a lépést kell megkeresni, ahol az **előző** állapotban még nem volt, a következőben már igen.

A `volt` változó mindig az előző állapotot őrzi. Ha a sor eltűnik, majd visszajön, a feltétel másodszor is teljesül, és a frissebb szerző felülírja a régit.

A Git ezt `git blame` néven tudja: minden sor mellé odaírja, melyik commit hozta. Hibakeresésnél nem bűnöst keresünk vele, hanem az üzenetet: miért került oda.
"""
MISTAKES = [
    (
        "Az első szerzőt adja, aki valaha beírta, akkor is, ha közben kivették.",
        """
def kie(elozmeny, sor):
    jelenlegi = None
    volt = False
    for szerzo, sorok in elozmeny:
        van = sor in sorok
        if van and jelenlegi is None:
            jelenlegi = szerzo
        volt = van
    return jelenlegi if volt else None


print(kie($elozmeny, "$sor"))
""",
    ),
    (
        "Az utolsó mentőt adja, pedig ő talán hozzá sem nyúlt ehhez a sorhoz.",
        """
def kie(elozmeny, sor):
    jelenlegi = None
    volt = False
    for szerzo, sorok in elozmeny:
        van = sor in sorok
        if van:
            jelenlegi = szerzo
        volt = van
    return jelenlegi if volt else None


print(kie($elozmeny, "$sor"))
""",
    ),
    (
        "Akkor is nevet mond, ha a sor már nincs a szövegben.",
        """
def kie(elozmeny, sor):
    jelenlegi = None
    volt = False
    for szerzo, sorok in elozmeny:
        van = sor in sorok
        if van and not volt:
            jelenlegi = szerzo
        volt = van
    return jelenlegi


print(kie($elozmeny, "$sor"))
""",
    ),
]

PEOPLE = ["Bea", "Dani", "Kata", "Marci", "Zoli"]
LINES = ["Ég a lámpa még", "Hazafelé tart az eső", "Nem kell több szó", "Üres a megálló", "Várj meg a sarkon"]


def make(rng):
    a, b, c, d = rng.sample(PEOPLE, 4)
    x, y, z = rng.sample(LINES, 3)
    history = [(a, [x]), (b, [x, y]), (c, [y]), (d, [y, x]), (a, [y, x, z])]
    return {"sor": rng.choice([x, y]), "elozmeny": history}


def cases(rng, v):
    history = v["elozmeny"]
    lines = sorted({line for _, text in history for line in text})
    calls = [(history, v["sor"]), *((history, line) for line in lines), (history[:3], history[0][1][0]), ([], "Lá lá")]
    return [{"call": f"kie({h!r}, {line!r})"} for h, line in calls]
