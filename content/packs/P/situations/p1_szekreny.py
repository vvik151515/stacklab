TITLE = "Hány szerver fér a szekrénybe?"
CHAPTER = "P1"
OBJECTIVES = "P1.o2 P1.o4"

TASK = """
Egy szerverszekrény magasságát egységekben mérik. Ez a szekrény **$units egység** magas, ebből a kapcsolók és a kábelrendezők már **$reserved egységet** elfoglalnak. A szabad helyre egyforma, **$height egység** magas szerverek kerülnek, egymás fölé.

Írd ki, hány szerver fér el, és hány egység marad üresen. Szervert félbevágni nem lehet. A három adat a program elején áll; mindent ezekből számolj, mert az ellenőrzés más szekrényekkel is lefuttatja a programot.
"""
STARTER = """
egyseg = $units
foglalt = $reserved
magassag = $height

"""
SOLUTION = """
egyseg = $units
foglalt = $reserved
magassag = $height

szabad = egyseg - foglalt
szerverek = szabad // magassag
ures = szabad % magassag
print("Szerverek:", szerverek)
print("Üres egység:", ures)
"""
WHY = """
Két kérdés van, és mindkettő ugyanarra az osztásra vonatkozik: hányszor van meg egészben a `magassag` a szabad helyben (`//`), és mennyi marad ki (`%`). Előbb a foglalt egységeket kell levonni, mert a szervereknek csak a szabad hely jut.
"""
MISTAKES = [
    (
        "Az osztás tört számot ad (`/`), de szerverből csak egész darab fér el.",
        """
egyseg = $units
foglalt = $reserved
magassag = $height
szabad = egyseg - foglalt
print("Szerverek:", szabad / magassag)
print("Üres egység:", szabad % magassag)
""",
    ),
    (
        "A foglalt egységek nincsenek levonva: a szerverek nem kapják meg a teljes szekrényt.",
        """
egyseg = $units
foglalt = $reserved
magassag = $height
print("Szerverek:", egyseg // magassag)
print("Üres egység:", egyseg % magassag)
""",
    ),
    (
        "A darabszám jó, de a maradék a teljes magasságból készült, nem a szabad helyből.",
        """
egyseg = $units
foglalt = $reserved
magassag = $height
print("Szerverek:", (egyseg - foglalt) // magassag)
print("Üres egység:", egyseg % magassag)
""",
    ),
]


def make(rng):
    height = rng.choice([2, 3, 4])
    return {"units": rng.choice([24, 36, 42, 47, 48]), "reserved": height * rng.randint(1, 2) + 1, "height": height}


def cases(rng, v):
    out = [{}]
    for height in (2, 3, 4, 5):
        out.append(
            {"values": {"egyseg": rng.randint(20, 50), "foglalt": height * rng.randint(1, 2) - 1, "magassag": height}}
        )
    return out
