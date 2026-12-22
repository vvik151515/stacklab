TITLE = "Hullámos ő a feliratban"
CHAPTER = "F3"
OBJECTIVES = "F3.o3"

TASK = """
Egy filmklub régi feliratfájljában `õ` és `û` áll az `ő` és az `ű` helyén. A fájl eredetileg `cp1250` kódolású volt, de valaki `cp1252` táblázattal olvasta be. Vannak azonban sorok, amelyeket már kézzel kijavítottak.

Írj egy `javit(sorok)` függvényt, amely a feliratsorok új listáját adja. Azt a sort, amelyben van `õ`, `û`, `Õ` vagy `Û`, olvasd újra a helyes táblázattal; a többi maradjon változatlan. A kapott lista nem módosulhat.

A program végén írd ki soronként a javított feliratot: `$sorok`
"""
SOLUTION = """
def javit(sorok):
    kesz = []
    for sor in sorok:
        if any(jel in sor for jel in "õûÕÛ"):
            sor = sor.encode("cp1252").decode("cp1250")
        kesz.append(sor)
    return kesz


for sor in javit($sorok):
    print(sor)
"""
WHY = """
A rossz olvasatot úgy lehet visszacsinálni, ahogy keletkezett: ugyanazzal a táblázattal (`cp1252`) vissza bájtokká, és azokat a helyessel (`cp1250`) olvasni. Az `á`, az `é` és a többi közös betű mindkét táblázatban ugyanott van, ezért nem sérül.

A feltétel azért kell, mert a már kijavított sorban lévő `ő` nem is létezik a `cp1252` táblázatban, és az `encode` hibával leállna.
"""
MISTAKES = [
    (
        "Fordítva alakít: a két táblázat szerepe felcserélődött.",
        """
def javit(sorok):
    kesz = []
    for sor in sorok:
        if any(jel in sor for jel in "õûÕÛ"):
            sor = sor.encode("cp1250", errors="replace").decode("cp1252", errors="replace")
        kesz.append(sor)
    return kesz

for sor in javit($sorok):
    print(sor)
""",
    ),
    (
        "UTF-8 krikszkrakszként kezeli, pedig itt egy betűből egy betű lett.",
        """
def javit(sorok):
    kesz = []
    for sor in sorok:
        if any(jel in sor for jel in "õûÕÛ"):
            sor = sor.encode("cp1252").decode("utf-8", errors="ignore")
        kesz.append(sor)
    return kesz

for sor in javit($sorok):
    print(sor)
""",
    ),
    (
        "Csak a kisbetűket cseréli, a nagy Õ és Û kimarad.",
        """
def javit(sorok):
    return [sor.replace("õ", "ő").replace("û", "ű") for sor in sorok]

for sor in javit($sorok):
    print(sor)
""",
    ),
]

LINES = [
    "Hol van a fûtõ? Elõbb még itt volt.",
    "Õ az, akit kerestünk.",
    "Jó estét, Győző!",
    "Ûrhajó? Itt, a réten?",
    "Nem hiszem el…",
    "– Várj meg! – mondta a nõ.",
]


def make(rng):
    return {"sorok": rng.sample(LINES, 3)}


def cases(rng, v):
    lists = [v["sorok"], LINES, ["Kész."], [], ["ÕÛõû áéíóöúü ÁÉÍÓÖÚÜ"], ["Már jó: őű"]]
    return [{"call": f"javit({x!r})"} for x in lists]
