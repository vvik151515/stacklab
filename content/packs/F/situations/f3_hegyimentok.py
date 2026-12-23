TITLE = "Üzenet darabokban"
CHAPTER = "F3"
OBJECTIVES = "F3.o5"

TASK = """
A hegyimentők kézi adóvevője szöveget is tud küldeni, de egy adásban legfeljebb **$hely bájt** mehet át, UTF-8 kódolással. A hosszabb üzenetet több adásra kell bontani. A vevő minden adást külön olvas el, ezért egyetlen karakter sem lehet kettévágva.

Írj egy `adasok(szoveg, hely)` függvényt, amely az üzenet darabjait adja listában. Minden darab a lehető legtöbb karaktert vigye, és egymás után írva az eredeti szöveget adják. Üres üzenetre üres lista az eredmény. A `hely` legalább 4.

A program végén írd ki a darabokat erre: `$szoveg`
"""
SOLUTION = """
def adasok(szoveg, hely):
    kesz = []
    mostani = ""
    for karakter in szoveg:
        if len((mostani + karakter).encode("utf-8")) > hely:
            kesz.append(mostani)
            mostani = ""
        mostani += karakter
    if mostani:
        kesz.append(mostani)
    return kesz


print(adasok("$szoveg", $hely))
"""
WHY = """
Az üzenet egyszer megy végig a cikluson. Minden karakternél az a kérdés, elfér-e még a mostani darabban. Ha nem, a darab kész, és a karakter egy újat kezd. A méretet a kódolt alakon mérjük, a darabot viszont karakterekből rakjuk össze, ezért csonka karakter nem is keletkezhet.

Az utolsó darab a cikluson kívül kerül a listára, mert utána már nem jön karakter, amely lezárná. Ez az ilyen „gyűjtögetős” ciklusok szokásos hibája: a vége lemarad.
"""
MISTAKES = [
    (
        "Karakterenként darabolsz, a korlát viszont bájtban van: az ékezetes darabok nem férnek bele egy adásba.",
        """
def adasok(szoveg, hely):
    return [szoveg[k : k + hely] for k in range(0, len(szoveg), hely)]


print(adasok("$szoveg", $hely))
""",
    ),
    (
        "A bájtokat vágtad egyforma darabokra, és a kettévágott karaktereket eldobtad. Így betűk hiányoznak az üzenetből.",
        """
def adasok(szoveg, hely):
    adat = szoveg.encode("utf-8")
    return [adat[k : k + hely].decode("utf-8", errors="ignore") for k in range(0, len(adat), hely)]


print(adasok("$szoveg", $hely))
""",
    ),
    (
        "Az utolsó darab lemaradt: a ciklus végén ami még a kezedben van, azt is a listára kell tenni.",
        """
def adasok(szoveg, hely):
    kesz = []
    mostani = ""
    for karakter in szoveg:
        if len((mostani + karakter).encode("utf-8")) > hely:
            kesz.append(mostani)
            mostani = ""
        mostani += karakter
    return kesz


print(adasok("$szoveg", $hely))
""",
    ),
]

MESSAGES = ["Sérült a gerincnél, létra kell", "Köd, a tetőről visszafordulunk", "Két fő jól van, egy hűtőzött", "Kötél és hordágy az őrházhoz", "Szélvihar jön, húzódjatok fedél alá"]


def make(rng):
    return {"szoveg": rng.choice(MESSAGES), "hely": rng.randint(6, 12)}


def cases(rng, v):
    groups = [(v["szoveg"], v["hely"]), ("", 8), ("jó", 8), ("űűűű", 5), ("Eger", 4), ("abcd€", 6), ("hó 😀 jég", 5)]
    groups.append((rng.choice(MESSAGES), rng.randint(5, 20)))
    return [{"call": f"adasok({text!r}, {size})"} for text, size in groups]
