TITLE = "Szöveg a kulcstartó chipjén"
CHAPTER = "F3"
OBJECTIVES = "F3.o5"

TASK = """
Egy bolt érintésre olvasható kulcstartókat árul, amelyekre a vevő saját szöveget írhat. A chipen **$hely bájt** hely van, a szöveg UTF-8 kódolású. A hosszabb szöveget a gép levágja, és a végére három pontot tesz egyetlen karakterként (`…`, U+2026), hogy látsszon a hiány.

Írj egy `chipre(szoveg, hely)` függvényt. Ha a szöveg elfér, változatlanul adja vissza. Ha nem, a **lehető legtöbb** karaktert tartsa meg az elejéből úgy, hogy a `…` jellel együtt is elférjen, és egyetlen karakter se legyen csonka. A `hely` legalább 3.

A program végén írd ki az eredményt erre: `$szoveg`
"""
SOLUTION = """
def chipre(szoveg, hely):
    adat = szoveg.encode("utf-8")
    if len(adat) <= hely:
        return szoveg
    return adat[: hely - len("…".encode("utf-8"))].decode("utf-8", errors="ignore") + "…"


print(chipre("$szoveg", $hely))
"""
WHY = """
A korlát bájtban van, ezért a kódolt alakot kell mérni és vágni. A `…` egyetlen karakter, de **három** bájt, és ennek a helyét előre le kell vonni.

Az `errors="ignore"` itt biztonságos: a szöveg érvényes volt, tehát csak a vágás helyén maradhatott csonka karakter.
"""
MISTAKES = [
    (
        "Karakterben mér és vág, ezért az ékezetes szöveg nem fér el a chipen.",
        """
def chipre(szoveg, hely):
    if len(szoveg) <= hely:
        return szoveg
    return szoveg[: hely - 1] + "…"

print(chipre("$szoveg", $hely))
""",
    ),
    (
        "A három pontnak egy bájtot hagy, pedig három kell.",
        """
def chipre(szoveg, hely):
    adat = szoveg.encode("utf-8")
    if len(adat) <= hely:
        return szoveg
    return adat[: hely - 1].decode("utf-8", errors="ignore") + "…"

print(chipre("$szoveg", $hely))
""",
    ),
    (
        "A csonka karakter helyén helyettesítő jel marad.",
        """
def chipre(szoveg, hely):
    adat = szoveg.encode("utf-8")
    if len(adat) <= hely:
        return szoveg
    return adat[: hely - 3].decode("utf-8", errors="replace") + "…"

print(chipre("$szoveg", $hely))
""",
    ),
]

TEXTS = ["Ha megtalálod, hívd Őri Örsöt!", "Bőröndkulcs, tűzoltóság mögött", "Gyógyszerérzékenység: penicillin"]


def make(rng):
    return {"szoveg": rng.choice(TEXTS), "hely": rng.choice([16, 20, 24])}


def cases(rng, v):
    calls = [f"chipre({v['szoveg']!r}, {v['hely']})"]
    calls += [f"chipre({'őűőűőű'!r}, {n})" for n in (12, 11, 10)]
    calls += ["chipre('abc', 3)", "chipre('abcd', 3)", "chipre('', 5)", f"chipre({rng.choice(TEXTS)!r}, {rng.randint(5, 30)})"]
    return [{"call": c} for c in calls]
