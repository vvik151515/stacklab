TITLE = "Mennyi van a raktárban összesen?"
CHAPTER = "P6"
OBJECTIVES = "P6.o1 P6.o6"

TASK = """
Egy raktárban minden szállításkor feljegyzik, miből mennyi érkezett. A mai jegyzet: `$jegyzet`. A tételeket vessző választja el, a név és a darabszám között kettőspont áll. Ugyanaz az áru többször is előfordulhat.

Írj egy `osszevon(jegyzet)` függvényt, amely ugyanilyen alakú szöveget ad vissza, de minden áru csak egyszer szerepel benne, az összes darabszámával. Az áruk abban a sorrendben maradjanak, ahogy először előfordultak. Üres jegyzetre üres szöveg az eredmény.

A program végén írd ki a mai jegyzet összevont alakját.
"""
SOLUTION = """
def osszevon(jegyzet):
    if not jegyzet:
        return ""
    nevek = []
    darabok = []
    for tetel in jegyzet.split(","):
        nev, darab = tetel.split(":")
        if nev in nevek:
            darabok[nevek.index(nev)] += int(darab)
        else:
            nevek.append(nev)
            darabok.append(int(darab))
    return ",".join([f"{nev}:{darab}" for nev, darab in zip(nevek, darabok)])


print(osszevon("$jegyzet"))
"""
WHY = """
Két lista halad együtt: az egyikben a nevek, a másikban ugyanazon a helyen a darabszámok. Ha a név már szerepel, az `index` megmondja, melyik számot kell növelni; ha nem, mindkét lista végére kerül egy új elem.

A darabszámot a beolvasáskor kell számmá alakítani. Szövegként az összeadás összefűzné őket: `"40"` és `"15"` együtt `"4015"`.
"""
MISTAKES = [
    (
        "A darabszámok szövegek maradtak, ezért az összeadás összefűzi őket.",
        """
def osszevon(jegyzet):
    if not jegyzet:
        return ""
    nevek = []
    darabok = []
    for tetel in jegyzet.split(","):
        nev, darab = tetel.split(":")
        if nev in nevek:
            darabok[nevek.index(nev)] += darab
        else:
            nevek.append(nev)
            darabok.append(darab)
    return ",".join([f"{nev}:{darab}" for nev, darab in zip(nevek, darabok)])

print(osszevon("$jegyzet"))
""",
    ),
    (
        "Az ismétlődő áruból csak az utolsó szállítás marad meg, a korábbi darabszám elvész.",
        """
def osszevon(jegyzet):
    if not jegyzet:
        return ""
    nevek = []
    darabok = []
    for tetel in jegyzet.split(","):
        nev, darab = tetel.split(":")
        if nev in nevek:
            darabok[nevek.index(nev)] = int(darab)
        else:
            nevek.append(nev)
            darabok.append(int(darab))
    return ",".join([f"{nev}:{darab}" for nev, darab in zip(nevek, darabok)])

print(osszevon("$jegyzet"))
""",
    ),
    (
        "Az ismétlődő áru második szállítása mindig a legutóbb felvett áruhoz adódik hozzá, nem a sajátjához.",
        """
def osszevon(jegyzet):
    if not jegyzet:
        return ""
    nevek = []
    darabok = []
    for tetel in jegyzet.split(","):
        nev, darab = tetel.split(":")
        if nev in nevek:
            darabok[-1] += int(darab)
        else:
            nevek.append(nev)
            darabok.append(int(darab))
    return ",".join([f"{nev}:{darab}" for nev, darab in zip(nevek, darabok)])

print(osszevon("$jegyzet"))
""",
    ),
]
GOODS = ["csavar", "anya", "szeg", "tipli", "alátét", "zsanér", "kilincs"]


def note(rng, order):
    names = rng.sample(GOODS, max(order) + 1)
    return ",".join(f"{names[k]}:{rng.randint(5, 60)}" for k in order)


def make(rng):
    return {"jegyzet": note(rng, [0, 1, 0, 2])}


def cases(rng, v):
    notes = [
        v["jegyzet"],
        note(rng, [0, 1, 2, 1, 0, 1]),
        note(rng, [0]),
        "",
        note(rng, [0, 0, 0]),
        note(rng, [0, 1, 2]),
    ]
    return [{"call": f"osszevon('{n}')"} for n in notes]
