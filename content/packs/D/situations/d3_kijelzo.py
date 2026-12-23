TITLE = "Nem fér ki a kijelzőre"
CHAPTER = "D3"
OBJECTIVES = "D3.o5"
DESCRIBED = "mod:textwrap"

TASK = """
Egy uszoda kijelzője egyetlen, legfeljebb $hossz jel hosszú sort tud mutatni. A hosszabb üzenetet szóhatáron kell elvágni, és három ponttal jelezni, hogy van folytatása. Mielőtt magad írnád meg, megnézted a szabványos könyvtárat, és ezt találtad:

> **textwrap.shorten(text, width, \\*, …, placeholder=' [...]')** Collapse and truncate the given *text* to fit in the given *width*.
>
> First the whitespace in *text* is collapsed (all whitespace is replaced by single spaces). If the result fits in the *width*, it is returned. Otherwise, enough words are dropped from the end so that the remaining words plus the *placeholder* fit within *width*.

A `*` utáni paramétereknek névvel kell értéket adni. A *whitespace* a szóköz, a tabulátor és a sorvége közös neve.

Írj egy `kijelzo(uzenet, hossz)` függvényt. Az eredmény legfeljebb `hossz` jelből áll, a három ponttal együtt. A három pont **közvetlenül** az utolsó szó után áll: `Ma délután a nagymedence...`. Az egymás melletti szóközökből egy marad.

Próbáld ki rövid és hosszú üzenettel is. A program végén ezt írd ki: `kijelzo("$uzenet", $hossz)`.
"""
SOLUTION = """
import textwrap


def kijelzo(uzenet, hossz):
    return textwrap.shorten(uzenet, hossz, placeholder="...")


print(kijelzo("$uzenet", $hossz))
"""
WHY = """
A leírásból három dolog derül ki, és mindhárom számít. A *placeholder* alapértéke ` [...]`, tehát a három pontot külön kell kérni. A *width* a **teljes** hossz, a jelzéssel együtt, ezért nem kell hármat levonni belőle. Az *all whitespace is replaced by single spaces* pedig akkor is érvényes, ha az üzenet kifér: a dupla szóköz így is eltűnik.

A kész művelet egyetlen sor. Saját megoldást írni nem hiba, de akkor ugyanezekre az esetekre neked kell gondolnod, és neked kell tesztelned is őket.
"""
MISTAKES = [
    (
        "Szó közepén vág, és a dupla szóközöket sem kezeli.",
        """
def kijelzo(uzenet, hossz):
    if len(uzenet) <= hossz:
        return uzenet
    return uzenet[: hossz - 3] + "..."


print(kijelzo("$uzenet", $hossz))
""",
    ),
    (
        "Nem adta meg a jelzést, ezért az alapértéke került a sor végére: szóköz és `[...]`.",
        """
import textwrap


def kijelzo(uzenet, hossz):
    return textwrap.shorten(uzenet, hossz)


print(kijelzo("$uzenet", $hossz))
""",
    ),
    (
        "A három pont hosszát levonta a szélességből, pedig a `width` már azzal együtt értendő. Így néha feleslegesen marad el egy szó.",
        """
import textwrap


def kijelzo(uzenet, hossz):
    return textwrap.shorten(uzenet, hossz - 3, placeholder="...")


print(kijelzo("$uzenet", $hossz))
""",
    ),
]


def make(rng):
    mikor = rng.choice(["Ma délután", "Holnap reggel", "Szombaton", "Vasárnap este", "Jövő kedden"])
    hol = rng.choice(["a nagymedence", "a tanmedence", "a csúszda", "a szauna"])
    return {"uzenet": f"{mikor} {hol} karbantartás miatt zárva tart", "hossz": rng.randint(28, 36)}


def cases(rng, v):
    calls = [
        (v["uzenet"], v["hossz"]),
        ("Jó  úszást   kívánunk!", 20),
        ("Jó  úszást   kívánunk!", 19),
        ("Kérjük, zuhanyozz úszás előtt", rng.randint(19, 28)),
        ("A víz ma 27 fokos", 17),
        ("A víz ma 27 fokos", 16),
        ("A víz ma 27 fokos", 15),
    ]
    return [{"call": f"kijelzo({text!r}, {width})"} for text, width in calls]
