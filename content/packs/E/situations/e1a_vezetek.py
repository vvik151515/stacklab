TITLE = "Hol szivárog?"
CHAPTER = "E1a"
OBJECTIVES = "E1a.o3"

TASK = """
Egy öntözőrendszer vezetékén 0-tól $utolso-ig számozott mérőpontok vannak. A 0. ponton biztosan van nyomás, az utolsó, $utolso. ponton biztosan nincs: valahol a kettő között egyetlen szivárgás van, és onnantól a nyomás elvész.

Írj egy `szivargas(utolso, van_nyomas)` függvényt. A `van_nyomas(pont)` elküld valakit megnézni egy pontot, és `True` vagy `False` értéket ad. Az eredmény a szivárgás két oldalán lévő **szomszédos** pontok párja: az utolsó nyomás alatti és az első nyomás nélküli.

Egy pont megnézése fél óra, ezért $utolso pontnál legfeljebb **$probak** hívás engedhető meg. A program végén próbáld ki úgy, hogy a nyomás ettől a ponttól hiányzik: $hol.
"""
SOLUTION = """
def szivargas(utolso, van_nyomas):
    jo, rossz = 0, utolso
    while rossz - jo > 1:
        kozep = (jo + rossz) // 2
        if van_nyomas(kozep):
            jo = kozep
        else:
            rossz = kozep
    return jo, rossz


print(szivargas($utolso, lambda pont: pont < $hol))
"""
WHY = """
A két végpontot nem kell megnézetni, mert a feladat megmondta, milyenek. Minden hívás a megmaradt szakasz felét zárja ki.

A ciklus akkor áll le, amikor a két pont szomszédos: éppen ez a keresett pár. Ha a feltétel `> 0` volna, a közép egybeesne a jó oldallal, és a program soha nem érne véget.
"""
MISTAKES = [
    (
        "Sorban nézi meg a pontokat: a válasz jó, de sokkal több hívás kell hozzá.",
        """
def szivargas(utolso, van_nyomas):
    jo, rossz = 0, utolso
    while van_nyomas(jo + 1):
        jo += 1
    return jo, jo + 1


print(szivargas($utolso, lambda pont: pont < $hol))
""",
    ),
    (
        "Felcserélte a két oldalt: nyomás esetén a rossz végpontot húzza be.",
        """
def szivargas(utolso, van_nyomas):
    jo, rossz = 0, utolso
    while rossz - jo > 1:
        kozep = (jo + rossz) // 2
        if not van_nyomas(kozep):
            jo = kozep
        else:
            rossz = kozep
    return jo, rossz


print(szivargas($utolso, lambda pont: pont < $hol))
""",
    ),
    (
        "Túl korán áll meg, a két visszaadott pont nem mindig szomszédos.",
        """
def szivargas(utolso, van_nyomas):
    jo, rossz = 0, utolso
    while rossz - jo > 2:
        kozep = (jo + rossz) // 2
        if van_nyomas(kozep):
            jo = kozep
        else:
            rossz = kozep
    return jo, rossz


print(szivargas($utolso, lambda pont: pont < $hol))
""",
    ),
]


def _limit(last):
    calls = 0
    while 2**calls < last:
        calls += 1
    return calls


def make(rng):
    last = rng.choice([100, 200, 500, 800])
    return {"utolso": last, "probak": _limit(last), "hol": rng.randint(last // 3, last - 20)}


def cases(rng, v):
    pairs = [(v["utolso"], v["hol"]), (v["utolso"], 1), (v["utolso"], v["utolso"]), (1, 1), (2, 1), (3, 2), (64, 33)]
    watch = "(lambda h: (szivargas({n}, lambda p: h.append(p) or p < {k}), len(h) <= {m}))([])"
    return [{"call": watch.format(n=n, k=k, m=_limit(n))} for n, k in pairs]
