TITLE = "Melyik szó új a leckében?"
CHAPTER = "M1"
OBJECTIVES = "M1.o1"
KIND = "debug"

TASK = """
Egy nyelvkönyv minden leckéhez kigyűjti azokat a szavakat, amelyek a korábbi olvasmányokban még nem szerepeltek. A szerkesztő szerint a lista tele van olyan szavakkal, amelyeket a tanulók már ismernek.

Az `uj_szavak(regi, lecke)` két szöveget kap, és a lecke új szavait adja vissza listában, kisbetűvel, az első előfordulás sorrendjében, mindegyiket egyszer. A szavakhoz `.`, `,`, `!` és `?` tapadhat; ezek nem részei a szónak. Keresd meg, miért ad túl sok szót, és javítsd ki.

A program végén ez a hívás áll: a korábbi olvasmány `$regi`, a lecke `$lecke`.
"""
STARTER = """
def darabol(szoveg):
    for jel in ".,!?":
        szoveg = szoveg.replace(jel, " ")
    return szoveg.lower().split()


def uj_szavak(regi, lecke):
    ismert = regi.split()
    ujak = []
    for szo in darabol(lecke):
        if szo not in ismert:
            ujak.append(szo)
    return ujak


print(uj_szavak("$regi", "$lecke"))
"""
SOLUTION = """
def darabol(szoveg):
    for jel in ".,!?":
        szoveg = szoveg.replace(jel, " ")
    return szoveg.lower().split()


def uj_szavak(regi, lecke):
    ismert = set(darabol(regi))
    ujak = []
    for szo in darabol(lecke):
        if szo not in ismert and szo not in ujak:
            ujak.append(szo)
    return ujak


print(uj_szavak("$regi", "$lecke"))
"""
WHY = """
A lecke szavai a `darabol` függvényen mentek át, a régi szövegé nem. Ott `Kutya` és `alszik.` állt, itt `kutya` és `alszik`, és a gép ezeket különböző szónak látja.

Két szöveget csak akkor lehet összevetni, ha **ugyanaz a bontás** készítette elő őket. Ezért van a bontás külön függvényben: mindkét oldalon azt kell hívni.

A második hiba, hogy egy új szó annyiszor került a listába, ahányszor előfordult. Ezt a `szo not in ujak` feltétel intézi el.
"""
MISTAKES = [
    (
        "A régi szöveget kisbetűsíti, de az írásjelek rajta maradnak.",
        """
def darabol(szoveg):
    for jel in ".,!?":
        szoveg = szoveg.replace(jel, " ")
    return szoveg.lower().split()

def uj_szavak(regi, lecke):
    ismert = regi.lower().split()
    ujak = []
    for szo in darabol(lecke):
        if szo not in ismert and szo not in ujak:
            ujak.append(szo)
    return ujak

print(uj_szavak("$regi", "$lecke"))
""",
    ),
    (
        "A bontást javítja, de az ismétlődő új szó többször kerül a listába.",
        """
def darabol(szoveg):
    for jel in ".,!?":
        szoveg = szoveg.replace(jel, " ")
    return szoveg.lower().split()

def uj_szavak(regi, lecke):
    ismert = darabol(regi)
    return [szo for szo in darabol(lecke) if szo not in ismert]

print(uj_szavak("$regi", "$lecke"))
""",
    ),
]

ALAK = ["kutya", "macska", "gyerek", "kertész", "postás", "tanár", "madár", "szomszéd"]
TESZ = ["alszik", "szalad", "énekel", "ebédel", "integet", "olvas", "nevet", "főz"]


def make(rng):
    alak = rng.sample(ALAK, 3)
    tesz = rng.sample(TESZ, 3)
    regi = f"A {alak[0]} {tesz[0]}. A {alak[1]} {tesz[1]}!"
    lecke = f"{alak[0].capitalize()}, {alak[2]}! A {alak[2]} {tesz[2]}, a {alak[1]} {tesz[0]}."
    return {"regi": regi, "lecke": lecke}


def cases(rng, v):
    groups = [
        (v["regi"], v["lecke"]),
        ("Jó reggelt!", "jó? JÓ. reggelt, estét, estét!"),
        ("", "Hol a híd?"),
        ("Van itt valaki?", "Van. Itt! Valaki"),
        ("Ez,az", "az ez amaz"),
    ]
    return [{"call": f"uj_szavak({', '.join(repr(arg) for arg in args)})"} for args in groups]
