TITLE = "Órarend egy másik rendszerből"
CHAPTER = "P8"
OBJECTIVES = "P8.o1 P8.o5"

TASK = """
Egy régi iskolai program az `orarend.txt` fájlba menti az órarendet: az első sor a fejléc, a többi egy-egy óra, a mezők között pontosvessző. A mezők száma és sorrendje évente változik, de az első mindig a tantárgy, és mindig van `tanár` nevű oszlop. $leiras

A program írja ki az órák számát, és azokat a tantárgyakat, amelyekhez nincs tanár megadva:

- `Órák: 5`
- `Nincs tanár: Kémia, Ének`, vagy ha mindenhol van: `Nincs tanár: minden órához van`

A `tiszta.txt` fájlba, **UTF-8** kódolással, kerüljön soronként a tantárgy és a tanára, szóközzel elválasztva; a tanár nélküli órák maradjanak ki belőle.
"""
SOLUTION = """
osszes = 0
hianyzik = []
with open("orarend.txt", encoding="$kodolas") as be, open("tiszta.txt", "w", encoding="utf-8") as ki:
    fejlec = be.readline().strip().split(";")
    hely = fejlec.index("tanár")
    for sor in be:
        mezok = sor.strip().split(";")
        osszes += 1
        if mezok[hely]:
            print(mezok[0], mezok[hely], file=ki)
        else:
            hianyzik.append(mezok[0])
print("Órák:", osszes)
print("Nincs tanár:", ", ".join(hianyzik) or "minden órához van")
"""
WHY = """
A kódolást olvasáskor a **fájl** szabja meg, íráskor te. Ezért van a két `open` hívásban két különböző `encoding`.

A fejlécet a `readline` viszi el, így a ciklus már az első valódi órától indul. Az oszlop helyét a fejlécből kell megkeresni, mert évente változik. Rossz kódolással éppen a `tanár` szó az, amely nem lenne megtalálható.
"""
MISTAKES = [
    (
        "A fejlécet is órának számolja, mert nem olvasta be külön.",
        """
osszes = 0
hianyzik = []
with open("orarend.txt", encoding="$kodolas") as be, open("tiszta.txt", "w", encoding="utf-8") as ki:
    fejlec = be.readline().strip().split(";")
    hely = fejlec.index("tanár")
    osszes += 1
    for sor in be:
        mezok = sor.strip().split(";")
        osszes += 1
        if mezok[hely]:
            print(mezok[0], mezok[hely], file=ki)
        else:
            hianyzik.append(mezok[0])
print("Órák:", osszes)
print("Nincs tanár:", ", ".join(hianyzik) or "minden órához van")
""",
    ),
    (
        "A tanárt a második oszlopban keresi, pedig a helye évente változik.",
        """
osszes = 0
hianyzik = []
with open("orarend.txt", encoding="$kodolas") as be, open("tiszta.txt", "w", encoding="utf-8") as ki:
    fejlec = be.readline().strip().split(";")
    hely = 1
    for sor in be:
        mezok = sor.strip().split(";")
        osszes += 1
        if mezok[hely]:
            print(mezok[0], mezok[hely], file=ki)
        else:
            hianyzik.append(mezok[0])
print("Órák:", osszes)
print("Nincs tanár:", ", ".join(hianyzik) or "minden órához van")
""",
    ),
    (
        "UTF-8 kódolásúnak veszi a bemenetet. A régi program nem úgy írta, ezért az olvasás hibával áll le, vagy a fejléc első mezője elé láthatatlan jel kerül.",
        """
osszes = 0
hianyzik = []
with open("orarend.txt", encoding="ascii") as be, open("tiszta.txt", "w", encoding="utf-8") as ki:
    fejlec = be.readline().strip().split(";")
    hely = fejlec.index("tanár")
    for sor in be:
        mezok = sor.strip().split(";")
        osszes += 1
        if mezok[hely]:
            print(mezok[0], mezok[hely], file=ki)
        else:
            hianyzik.append(mezok[0])
print("Órák:", osszes)
print("Nincs tanár:", ", ".join(hianyzik) or "minden órához van")
""",
    ),
]


def make(rng):
    if rng.random() < 0.6:
        return {"kodolas": "cp1250", "leiras": "A leírása szerint a kódolás `cp1250`."}
    return {"kodolas": "utf-8-sig", "leiras": "A fájl UTF-8 kódolású, de a program BOM-ot is tesz az elejére."}


def cases(rng, v):
    code = {"cp1250": "cp1250", "utf-8-sig": "utf-8-sig"}[v["kodolas"]]
    lessons = [
        ("Kémia", ""),
        ("Ének", "Tóth Őrs"),
        ("Fizika", "Szűcs Éva"),
        ("Földrajz", "Kő Pál"),
        ("Történelem", ""),
        ("Rajz", "Űr Ida"),
    ]

    def table(order, rows):
        lines = [";".join(order)]
        for subject, teacher in rows:
            other = {
                "tantárgy": subject,
                "tanár": teacher,
                "terem": str(rng.randint(100, 220)),
                "nap": rng.choice(["hétfő", "kedd", "péntek"]),
            }
            lines.append(";".join(other[name] for name in order))
        return "\n".join(lines) + "\n"

    tables = [
        table(["tantárgy", "terem", "tanár", "nap"], rng.sample(lessons, 5)),
        table(["tantárgy", "nap", "terem", "tanár"], rng.sample(lessons, 6)),
        table(["tantárgy", "terem", "tanár"], lessons[2:4]),
        table(["tantárgy", "nap", "tanár"], lessons[:1]),
    ]
    return [{"files": {"orarend.txt": t}, "encodings": {"orarend.txt": code}} for t in tables]
