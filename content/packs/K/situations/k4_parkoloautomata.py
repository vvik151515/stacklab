TITLE = "Az ismeretlen automata"
CHAPTER = "K4"
OBJECTIVES = "K4.o1"

TASK = """
Egy parkolóautomata díjszabásáról nincs leírás, csak a program van meg. Mielőtt bárki hozzányúl, rögzíteni kell, mit csinál most.

Írj egy `valtasok(f, tol, ig)` függvényt. Végignézi az `f(perc)` értékét `tol` és `ig` között (mindkettőt beleértve), és minden olyan helyen, ahol az eredmény **megváltozik**, felveszi a váltás előtti és utáni percet is. Az eredmény `(perc, érték)` párok listája növekvő sorrendben. Az első és az utolsó vizsgált perc mindig legyen benne. Egy perc csak egyszer szerepelhet.

Próbáld ki ezzel az automatával, `0` és `$ig` között: `lambda perc: 0 if perc <= $ingyen else (perc // $lepes + 1) * $ar`.
"""
SOLUTION = """
def valtasok(f, tol, ig):
    percek = {tol, ig}
    for perc in range(tol, ig):
        if f(perc) != f(perc + 1):
            percek.add(perc)
            percek.add(perc + 1)
    return [(perc, f(perc)) for perc in sorted(percek)]


print(valtasok(lambda perc: 0 if perc <= $ingyen else (perc // $lepes + 1) * $ar, 0, $ig))
"""
WHY = """
A lista egy kész jellemző teszt: a várt értékek a programból jönnek, a bemenetek pedig a szélek, ahol egy változtatás a leghamarabb elrontana valamit.

A két szomszédos perc együtt fontos. Ha csak a váltás utáni értéket rögzítenéd, egy eggyel korábbra csúszott határ észrevétlen maradna.
"""
MISTAKES = [
    (
        "Csak a váltás utáni percet veszi fel, az előttit nem.",
        """
def valtasok(f, tol, ig):
    percek = {tol, ig}
    for perc in range(tol, ig):
        if f(perc) != f(perc + 1):
            percek.add(perc + 1)
    return [(perc, f(perc)) for perc in sorted(percek)]


print(valtasok(lambda perc: 0 if perc <= $ingyen else (perc // $lepes + 1) * $ar, 0, $ig))
""",
    ),
    (
        "Az utolsó váltást nem veszi észre, mert eggyel korábban áll meg.",
        """
def valtasok(f, tol, ig):
    percek = {tol, ig}
    for perc in range(tol, ig - 1):
        if f(perc) != f(perc + 1):
            percek.add(perc)
            percek.add(perc + 1)
    return [(perc, f(perc)) for perc in sorted(percek)]


print(valtasok(lambda perc: 0 if perc <= $ingyen else (perc // $lepes + 1) * $ar, 0, $ig))
""",
    ),
    (
        "A két végpont kimarad, ha ott nincs váltás.",
        """
def valtasok(f, tol, ig):
    percek = set()
    for perc in range(tol, ig):
        if f(perc) != f(perc + 1):
            percek.add(perc)
            percek.add(perc + 1)
    return [(perc, f(perc)) for perc in sorted(percek)]


print(valtasok(lambda perc: 0 if perc <= $ingyen else (perc // $lepes + 1) * $ar, 0, $ig))
""",
    ),
]


def make(rng):
    step = rng.choice([30, 60])
    return {"ig": step * rng.randint(2, 4) + rng.randint(1, 20), "ingyen": rng.choice([10, 15, 20]), "lepes": step, "ar": rng.choice([200, 300, 450])}


def cases(rng, v):
    f = f"lambda p: 0 if p <= {v['ingyen']} else (p // {v['lepes']} + 1) * {v['ar']}"
    rows = [(f, 0, v["ig"]), ("lambda p: 5", 3, 9), ("lambda p: p >= 7", 0, 7), ("lambda p: p // 2", 0, 4), ("abs", 4, 4), ("lambda p: p == 5", 2, 8)]
    return [{"call": f"valtasok({a}, {b}, {c})"} for a, b, c in rows]
