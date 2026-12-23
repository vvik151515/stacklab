TITLE = "Címsor a színlapra"
CHAPTER = "F7"
OBJECTIVES = "F7.o2"
DESCRIBED = "meth:center"

TASK = """
Egy bábszínház színlapja írógépes hangulatú: a cím középen áll, kétoldalt `$jel` jelek töltik ki a sort. A dokumentációban ezt a műveletet találtad, eddig nem használtuk:

> **str.center(width[, fillchar])** Return centered in a string of length *width*. Padding is done using the specified *fillchar* (default is an ASCII space). The original string is returned if *width* is less than or equal to `len(s)`.

Írj egy `cimsor(cim, szelesseg)` függvényt:

- a cím előtt és után egy-egy szóköz legyen, a többi helyet a `$jel` jel töltse ki, összesen `szelesseg` hosszban;
- ha a cím a két szóközzel együtt már nem fér el, a függvény a címet adja vissza szóközök és jelek nélkül, változatlanul.

Mielőtt megírnád, próbáld ki a `center` műveletet egy elférő és egy túl hosszú szöveggel. A program végén írd ki az eredményt erre: `"$cim"`, $szelesseg.
"""
SOLUTION = """
def cimsor(cim, szelesseg):
    kozep = f" {cim} "
    if len(kozep) > szelesseg:
        return cim
    return kozep.center(szelesseg, "$jel")


print(cimsor("$cim", $szelesseg))
"""
WHY = """
A leírás három kérdésre felel. A `width` a **teljes** hossz, nem az, hogy hány jel kerüljön kétoldalra. A `fillchar` a kitöltő jel, szögletes zárójelben, tehát elhagyható: ha nem adod meg, szóköz lesz. Az utolsó mondat pedig a túl hosszú szövegről szól: változatlanul jön vissza.

Itt az utolsó mondat okozhat meglepetést. A „változatlan” a két szóközzel együtt értendő, hiszen a `center` azt a szöveget kapta. A feladat viszont szóköz nélkül kéri, ezért ezt az esetet külön kell kezelni.

Ha a kimaradó helyek száma páratlan, az egyik oldalra eggyel több jel jut. Hogy melyikre, arról a leírás nem beszél: a művelet eldönti, a program ne építsen rá.
"""
MISTAKES = [
    (
        "A túl hosszú címnél a két szóköz is az eredményben marad.",
        """
def cimsor(cim, szelesseg):
    return f" {cim} ".center(szelesseg, "$jel")

print(cimsor("$cim", $szelesseg))
""",
    ),
    (
        "A szélességet a jelek számának vette, ezért a sor túl hosszú.",
        """
def cimsor(cim, szelesseg):
    if len(cim) + 2 > szelesseg:
        return cim
    fel = "$jel" * (szelesseg // 2)
    return f"{fel} {cim} {fel}"

print(cimsor("$cim", $szelesseg))
""",
    ),
    (
        "Nem adta meg a kitöltő jelet, ezért szóközök kerültek kétoldalra.",
        """
def cimsor(cim, szelesseg):
    kozep = f" {cim} "
    if len(kozep) > szelesseg:
        return cim
    return kozep.center(szelesseg)

print(cimsor("$cim", $szelesseg))
""",
    ),
]

CIMEK = ["Vitéz László", "A só", "János vitéz", "Csizmás Kandúr", "Holle anyó", "Az aranyhal"]


def make(rng):
    cim = rng.choice(CIMEK)
    return {"cim": cim, "szelesseg": len(cim) + 2 + 2 * rng.randint(3, 8), "jel": rng.choice("*=~-")}


def cases(rng, v):
    cim = v["cim"]
    pairs = [
        (cim, v["szelesseg"]),
        (cim, len(cim) + 2),
        (cim, len(cim) + 1),
        (cim, 3),
        ("Mese", 10),
        ("", 6),
    ]
    return [{"call": f"cimsor({title!r}, {width})"} for title, width in pairs]
