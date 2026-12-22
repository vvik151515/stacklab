TITLE = "Értesítés a csoportról"
CHAPTER = "I5a"
OBJECTIVES = "I5a.o4"

TASK = """
Egy fényképmegosztó angol értesítést küld arról, kinek tetszett egy kép. Írj egy `ertesites(nevek, kepek)` függvényt. A `nevek` a kedvelők listája, a `kepek` a képek száma.

- `["Anna"], 1` → `"Anna liked your photo."`
- `["Anna", "Ben"], 3` → `"Anna and Ben liked 3 of your photos."`
- `["Anna", "Ben", "Cili"], 1` → `"Anna, Ben and 1 other liked your photo."`
- `["Anna", "Ben", "Cili", "Dani"], 1` → `"Anna, Ben and 2 others liked your photo."`
- ha a `nevek` üres: `"No one liked your photo yet."`, több képnél `"No one liked your photos yet."`

Legfeljebb két név jelenik meg. A program végén írd ki az eredményt ezekre: `$nevek`, `$kepek`
"""
SOLUTION = """
def ertesites(nevek, kepek):
    if not nevek:
        return f"No one liked your photo{'' if kepek == 1 else 's'} yet."
    tovabbi = len(nevek) - 2
    if tovabbi > 0:
        kik = f"{nevek[0]}, {nevek[1]} and {tovabbi} other{'' if tovabbi == 1 else 's'}"
    else:
        kik = " and ".join(nevek)
    mit = "your photo" if kepek == 1 else f"{kepek} of your photos"
    return f"{kik} liked {mit}."


print(ertesites($nevek, $kepek))
"""
WHY = """
Két, egymástól független rész van: **kik** és **mit**. Ha külön készülnek el, nem kell minden párosításra új mondatot írni.

Az *other* itt főnév, ezért kap többes számot: *1 other*, *2 others*. A *liked* múlt idő, és nem változik a személyek számával, ezért ez a mondat egyszerűbb, mint a jelen idejű *likes* / *like* volna. A jó megfogalmazás néha megspórol egy elágazást.
"""
MISTAKES = [
    (
        "Az összes kedvelő számát írja ki a további kedvelők száma helyett.",
        """
def ertesites(nevek, kepek):
    if not nevek:
        return f"No one liked your photo{'' if kepek == 1 else 's'} yet."
    if len(nevek) > 2:
        kik = f"{nevek[0]}, {nevek[1]} and {len(nevek)} others"
    else:
        kik = " and ".join(nevek)
    mit = "your photo" if kepek == 1 else f"{kepek} of your photos"
    return f"{kik} liked {mit}."

print(ertesites($nevek, $kepek))
""",
    ),
    (
        "Az other szó mindig többes számban áll, egyetlen további kedvelőnél is.",
        """
def ertesites(nevek, kepek):
    if not nevek:
        return f"No one liked your photo{'' if kepek == 1 else 's'} yet."
    if len(nevek) > 2:
        kik = f"{nevek[0]}, {nevek[1]} and {len(nevek) - 2} others"
    else:
        kik = " and ".join(nevek)
    mit = "your photo" if kepek == 1 else f"{kepek} of your photos"
    return f"{kik} liked {mit}."

print(ertesites($nevek, $kepek))
""",
    ),
    (
        "Pontosan három kedvelőnél mindhárom nevet kiírja, pedig legfeljebb kettő jelenhet meg.",
        """
def ertesites(nevek, kepek):
    if not nevek:
        return f"No one liked your photo{'' if kepek == 1 else 's'} yet."
    tovabbi = len(nevek) - 2
    if tovabbi > 1:
        kik = f"{nevek[0]}, {nevek[1]} and {tovabbi} others"
    elif len(nevek) == 3:
        kik = f"{nevek[0]}, {nevek[1]} and {nevek[2]}"
    else:
        kik = " and ".join(nevek)
    mit = "your photo" if kepek == 1 else f"{kepek} of your photos"
    return f"{kik} liked {mit}."

print(ertesites($nevek, $kepek))
""",
    ),
]

PEOPLE = ["Anna", "Ben", "Cili", "Dani", "Emma", "Feri", "Gabi"]


def make(rng):
    return {"nevek": rng.sample(PEOPLE, 3), "kepek": rng.choice([1, 2, 4, 6])}


def cases(rng, v):
    calls = [(v["nevek"], v["kepek"]), (PEOPLE[:1], 1), (PEOPLE[:2], 3), (PEOPLE[:3], 1), (PEOPLE[:5], 2), ([], 1), ([], 4)]
    return [{"call": f"ertesites({a!r}, {b})"} for a, b in calls]
