TITLE = "Hova tűntek a betűk a receptekből?"
CHAPTER = "F3"
OBJECTIVES = "F3.o3"
KIND = "debug"

TASK = """
Valaki digitalizálta a családi recepteskönyvet. A fájlok egy része régi, `cp1250` kódolású, a többi új, UTF-8. A beolvasó program nem áll le, és az új receptek jók, a régiekből viszont betűk hiányoznak: `tejföl` helyett `tejfl`.

Javítsd ki az `olvas(adat)` függvényt: a bájtokból a helyes szöveget adja vissza, bármelyik fajta fájlból jöttek. Ha az adat érvényes UTF-8, akkor az; különben `cp1250`.
"""
STARTER = """
def olvas(adat):
    return adat.decode("utf-8", errors="ignore")


print(olvas($regi))
print(olvas($uj))
"""
SOLUTION = """
def olvas(adat):
    szoveg = adat.decode("utf-8", errors="ignore")
    if szoveg.encode("utf-8") == adat:
        return szoveg
    return adat.decode("cp1250")


print(olvas($regi))
print(olvas($uj))
"""
WHY = """
Az `ignore` minden olyan bájtot nyom nélkül eldob, amely nem illik a UTF-8 szabályaiba. A régi fájlokban éppen az ékezetes betűk ilyenek. Valószínűleg azért került oda, hogy a program ne álljon le hibával: a hibaüzenet eltűnt, az ok megmaradt.

A sorrend fontos. A UTF-8 próba az első, mert a szabályai szigorúak: ha teljesülnek, bízhatsz benne. A `cp1250` minden bájtra talál valamilyen betűt, ezért ha azzal kezdenéd, az új receptek lennének krikszkrakszosak, hibaüzenet nélkül.
"""
MISTAKES = [
    (
        "Most minden fájlt `cp1250` szerint olvasol: a régiek jók lettek, az új receptekben viszont egy ékezetes betűből kettő lett.",
        """
def olvas(adat):
    return adat.decode("cp1250", errors="replace")


print(olvas($regi))
print(olvas($uj))
""",
    ),
    (
        "A `replace` legalább megmutatja a hibát, de a betű ettől még hiányzik. A régi fájlhoz a saját táblázata kell.",
        """
def olvas(adat):
    return adat.decode("utf-8", errors="replace")


print(olvas($regi))
print(olvas($uj))
""",
    ),
    (
        "A régi fájlt a nyugat-európai táblázattal olvastad, ezért az ő és az ű helyén hullámos vagy kalapos betű áll.",
        """
def olvas(adat):
    szoveg = adat.decode("utf-8", errors="ignore")
    if szoveg.encode("utf-8") == adat:
        return szoveg
    return adat.decode("cp1252")


print(olvas($regi))
print(olvas($uj))
""",
    ),
]

LINES = ["20 dkg főtt tészta", "sűrű tejföl", "őrölt fahéj, szegfűszeg", "főzőtejszín", "fűszerpaprika, őrölt bors", "gyümölcs, sütőtök", "kőrisbogyó helyett gyömbér", "füstölt sajt, zöldfűszer"]


def make(rng):
    old, new = rng.sample([line for line in LINES if "ő" in line or "ű" in line], 2)
    return {"regi": old.encode("cp1250"), "uj": new.encode("utf-8")}


def cases(rng, v):
    texts = rng.sample(LINES, 3)
    data = [v["regi"], v["uj"], b"liszt, cukor", b"", "sűrű főzelék".encode("cp1250")]
    data += [texts[0].encode("cp1250"), texts[1].encode("utf-8"), texts[2].encode("cp1250")]
    return [{"call": f"olvas({d!r})"} for d in data]
