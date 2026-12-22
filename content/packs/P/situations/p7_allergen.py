TITLE = "Melyik ételben van mogyoró?"
CHAPTER = "P7"
OBJECTIVES = "P7.o3 P7.o4"
KIND = "debug"

TASK = """
Egy konyha szótárban tartja, melyik étel milyen allergént tartalmaz. A vendég viszont fordítva kérdez: melyik ételt nem eheti? A `fordit(etelek)` függvénynek ezért allergén szerint kellene csoportosítania: a kulcs az allergén, az érték azoknak az ételeknek a rendezett listája, amelyekben benne van.

A program hiba nélkül lefut, de az eredmény rossz, és itt ez veszélyes. Keresd meg az okát, és javítsd ki. A függvény neve és paramétere maradjon; a kapott szótár nem változhat meg.
"""
STARTER = """
def fordit(etelek):
    eredmeny = {}
    lista = []
    for etel, allergenek in etelek.items():
        for allergen in allergenek:
            lista.append(etel)
            eredmeny[allergen] = lista
    return eredmeny


print(fordit($etelek))
"""
SOLUTION = """
def fordit(etelek):
    eredmeny = {}
    for etel in sorted(etelek):
        for allergen in etelek[etel]:
            eredmeny.setdefault(allergen, []).append(etel)
    return eredmeny


print(fordit($etelek))
"""
WHY = """
A kapott programban egyetlen lista van, és minden allergén erre mutat, ezért mindegyiknél ugyanaz a felsorolás látszik. A `setdefault` minden új allergénhez külön üres listát vesz fel, a meglévőt pedig visszaadja.

Ha az ételeket rendezve járod be, a listák maguktól rendezettek lesznek. Ugyanilyen jó, ha a végén rendezed őket.
"""
MISTAKES = [
    (
        "Allergénenként csak az utolsó étel maradt meg, mert az új lista felülírja a régit.",
        """
def fordit(etelek):
    eredmeny = {}
    for etel in sorted(etelek):
        for allergen in etelek[etel]:
            eredmeny[allergen] = [etel]
    return eredmeny

print(fordit($etelek))
""",
    ),
    (
        "Allergénenként csak az első étel van meg; a már létező kulcshoz nem kerül újabb.",
        """
def fordit(etelek):
    eredmeny = {}
    for etel in sorted(etelek):
        for allergen in etelek[etel]:
            if allergen not in eredmeny:
                eredmeny[allergen] = [etel]
    return eredmeny

print(fordit($etelek))
""",
    ),
    (
        "A listák a felvétel sorrendjében állnak, nincsenek rendezve.",
        """
def fordit(etelek):
    eredmeny = {}
    for etel, allergenek in etelek.items():
        for allergen in allergenek:
            eredmeny.setdefault(allergen, []).append(etel)
    return eredmeny

print(fordit($etelek))
""",
    ),
]

DISHES = ["almás pite", "brownie", "currys csirke", "halászlé", "palacsinta", "rakott tészta", "wok"]
ALLERGENS = ["glutén", "tej", "tojás", "mogyoró", "hal", "szója"]


def menu(rng, count):
    names = sorted(rng.sample(DISHES, count), reverse=True)
    shared, other = rng.sample(ALLERGENS, 2)
    rest = [a for a in ALLERGENS if a not in (shared, other)]
    out = {name: [shared, rng.choice(rest)] for name in names}
    out[names[0]] = [shared, other]
    return out


def make(rng):
    return {"etelek": menu(rng, 3)}


def cases(rng, v):
    plain = rng.choice(DISHES)
    menus = [v["etelek"], menu(rng, 4), menu(rng, 5), {plain: []}, {plain: ["tej"]}, {}]
    return [{"call": f"(lambda m: (sorted(fordit(m).items()), m))({m})"} for m in menus]
