TITLE = "Melyik süti nyert?"
CHAPTER = "F3"
OBJECTIVES = "F3.o4"

TASK = """
Az iskolai süteményversenyen telefonról lehetett szavazni, szabadon beírt szöveggel. Az eredménylistán a `Rétes` háromszor szerepel, külön-külön szavazatszámmal: van, aki kisbetűvel írta, van, akinek a telefonja bontott ékezetet küldött, és van, akinél fölösleges szóköz maradt.

Írj egy `eredmeny(szavazatok)` függvényt, amely szótárt ad: a süti neve → a szavazatok száma. A kulcs legyen kisbetűs, összevont ékezetekkel, a szavak között egyetlen szóközzel. A nem törhető szóköz is szóköz. Az üres vagy csak szóközből álló szavazat érvénytelen. Az ékezet számít: a `kremes` nem `krémes`.

A program végén írd ki az eredményt erre: `$szavazatok`
"""
SOLUTION = """
import unicodedata


def eredmeny(szavazatok):
    darab = {}
    for szavazat in szavazatok:
        suti = " ".join(unicodedata.normalize("NFC", szavazat).lower().split())
        if suti:
            darab[suti] = darab.get(suti, 0) + 1
    return darab


print(eredmeny($szavazatok))
"""
WHY = """
Az összehasonlító kulcs három dolgot egyesít: az ékezet két írásmódját (NFC), a kis- és nagybetűt, és a szóközöket. A `split` argumentum nélkül a nem törhető szóköznél is vág, ezért külön csere nem kell.

Az ékezetet itt nem szabad elhagyni, mert a feladat szerint megkülönböztet. Mindig a feladat dönti el, mit tekintünk azonosnak.
"""
MISTAKES = [
    (
        "Nincs normalizálás: a bontott ékezetű szavazat külön sütinek számít.",
        """
def eredmeny(szavazatok):
    darab = {}
    for szavazat in szavazatok:
        suti = " ".join(szavazat.lower().split())
        if suti:
            darab[suti] = darab.get(suti, 0) + 1
    return darab

print(eredmeny($szavazatok))
""",
    ),
    (
        "Csak a széleket tisztítja, a szavak közti dupla vagy nem törhető szóköz megmarad.",
        """
import unicodedata

def eredmeny(szavazatok):
    darab = {}
    for szavazat in szavazatok:
        suti = unicodedata.normalize("NFC", szavazat).lower().strip()
        if suti:
            darab[suti] = darab.get(suti, 0) + 1
    return darab

print(eredmeny($szavazatok))
""",
    ),
    (
        "Az ékezetet is elhagyja, ezért különböző sütik egybeesnek.",
        """
import unicodedata

def eredmeny(szavazatok):
    darab = {}
    for szavazat in szavazatok:
        betuk = [k for k in unicodedata.normalize("NFD", szavazat) if not unicodedata.combining(k)]
        suti = " ".join("".join(betuk).lower().split())
        if suti:
            darab[suti] = darab.get(suti, 0) + 1
    return darab

print(eredmeny($szavazatok))
""",
    ),
]

VOTES = ["Rétes", "rétes ", "Re\u0301tes", "Túrós pite", "túrós\u00a0pite", "TÚRÓS  PITE", "Krémes", "kremes", "Zserbó", ""]


def make(rng):
    return {"szavazatok": [*rng.sample(VOTES, 4), "Rétes", "re\u0301tes"]}


def cases(rng, v):
    lists = [v["szavazatok"], VOTES, ["Krémes", "kremes"], ["", "  ", "\u00a0"], ["túrós\u00a0pite", "Túrós  pite"], []]
    return [{"call": f"eredmeny({x!a})"} for x in lists]
