TITLE = "Mennyi az idő a lámpák szerint?"
CHAPTER = "F2"
OBJECTIVES = "F2.o1"

TASK = """
Egy múzeum toronyórájának nincs mutatója. Az idő négy számjegyét négy lámpaoszlop mutatja: óra tízes, óra egyes, perc tízes, perc egyes. Egy oszlopban négy lámpa van, fentről lefelé 8, 4, 2 és 1 értékkel. A kamera minden oszlopot fentről lefelé olvas be: az égő lámpa `1`, a sötét `0`.

Írj egy `ido(oszlopok)` függvényt, amely a négy szövegből az időt adja `"12:34"` alakban. Néha kiég vagy beragad egy lámpa: ha valamelyik oszlop 9-nél nagyobbat mutat, vagy ilyen időpont nem létezik (az óra legfeljebb 23, a perc legfeljebb 59), az eredmény `None`.

A program végén írd ki az eredményt erre: `$oszlopok`
"""
SOLUTION = """
def ido(oszlopok):
    jegyek = [int(oszlop, 2) for oszlop in oszlopok]
    if max(jegyek) > 9:
        return None
    ora = jegyek[0] * 10 + jegyek[1]
    perc = jegyek[2] * 10 + jegyek[3]
    if ora > 23 or perc > 59:
        return None
    return f"{ora:02}:{perc:02}"


print(ido($oszlopok))
"""
WHY = """
Kétféle számrendszer találkozik. Egy oszlopon **belül** kettes: 8, 4, 2, 1. Az oszlopok **között** tízes: az óra első jegye tízszer annyit ér, mint a második. Ezért négy külön átváltás kell, és nem egyetlen hosszú.

A 9 fölötti oszlop azért lehetséges, mert négy biten 16 érték van, és hat közülük nem számjegy. Ezt külön kell nézni: egy óra egyes helyén álló 10-esből (`1010`) és egy nullából 10 óra lenne, ami létező időpontnak látszik.
"""
MISTAKES = [
    (
        "Két oszlopot egyetlen kettes számként olvastál. Az oszlopok között tízes a váltás, nem tizenhatos.",
        """
def ido(oszlopok):
    if max([int(oszlop, 2) for oszlop in oszlopok]) > 9:
        return None
    ora = int(oszlopok[0] + oszlopok[1], 2)
    perc = int(oszlopok[2] + oszlopok[3], 2)
    if ora > 23 or perc > 59:
        return None
    return f"{ora:02}:{perc:02}"


print(ido($oszlopok))
""",
    ),
    (
        "Az oszlopot alulról fölfelé olvastad: a legfelső lámpa ér 8-at, nem a legalsó.",
        """
def ido(oszlopok):
    jegyek = [int(oszlop[::-1], 2) for oszlop in oszlopok]
    if max(jegyek) > 9:
        return None
    ora = jegyek[0] * 10 + jegyek[1]
    perc = jegyek[2] * 10 + jegyek[3]
    if ora > 23 or perc > 59:
        return None
    return f"{ora:02}:{perc:02}"


print(ido($oszlopok))
""",
    ),
    (
        "A 9-nél nagyobb oszlop átcsúszott: négy lámpa 15-ig is tud számolni, de az már nem számjegy.",
        """
def ido(oszlopok):
    jegyek = [int(oszlop, 2) for oszlop in oszlopok]
    ora = jegyek[0] * 10 + jegyek[1]
    perc = jegyek[2] * 10 + jegyek[3]
    if ora > 23 or perc > 59:
        return None
    return f"{ora:02}:{perc:02}"


print(ido($oszlopok))
""",
    ),
]


def _columns(hour, minute):
    return [f"{int(digit):04b}" for digit in f"{hour:02}{minute:02}"]


def make(rng):
    return {"oszlopok": _columns(rng.randint(10, 23), rng.randint(11, 59))}


def cases(rng, v):
    groups = [
        v["oszlopok"],
        _columns(rng.randint(0, 9), rng.randint(0, 9)),
        _columns(0, 0),
        _columns(23, 59),
        ["0010", "0100", "0000", "0000"],
        ["0001", "0010", "0110", "0000"],
        ["0000", "1010", "0011", "0000"],
        ["0001", "0001", "0010", "1101"],
    ]
    return [{"call": f"ido({g!r})"} for g in groups]
