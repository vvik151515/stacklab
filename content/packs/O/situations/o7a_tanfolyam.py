TITLE = "Csak azt az egyet vonja vissza"
CHAPTER = "O7a"
OBJECTIVES = "O7a.o4"

TASK = """
Egy tanfolyam órarendje Gitben van. Az előzmény az állapotok listája, a legrégebbi elöl; egy állapot szótár: nap → óra kezdete. Kiderült, hogy az egyik commit hibás volt. Az általa létrehozott állapot sorszáma, 0-tól számolva: `$melyik`.

Írj egy `visszavon(elozmeny, melyik)` függvényt (`melyik` legalább 1), amely úgy dolgozik, mint a `git revert`:

- a **legutolsó** állapotból indul;
- minden napnál, amelyet a hibás commit megváltoztatott, visszaállítja a commit **előtti** értéket; ha a nap előtte nem szerepelt, törli;
- ha a nap értéke azóta már megint változott, nem nyúl hozzá, hanem felveszi az ütközések listájára.

Az eredmény egy pár: az új állapot és az ütköző napok listája ábécérendben. A paraméterek ne változzanak. A program végén írd ki az eredményt erre: `$elozmeny`, `$melyik`.
"""
SOLUTION = """
def visszavon(elozmeny, melyik):
    elotte, utana = elozmeny[melyik - 1], elozmeny[melyik]
    uj = dict(elozmeny[-1])
    utkozes = []
    for nap in sorted(set(elotte) | set(utana)):
        if elotte.get(nap) == utana.get(nap):
            continue
        if uj.get(nap) != utana.get(nap):
            utkozes.append(nap)
        elif nap in elotte:
            uj[nap] = elotte[nap]
        else:
            del uj[nap]
    return uj, utkozes


print(visszavon($elozmeny, $melyik))
"""
WHY = """
A visszavonás nem ugyanaz, mint a régi állapot visszatöltése. Három állapotra van szükség: a hibás commit előttire, az utánira, és a mostanira. Az első kettő különbsége mondja meg, **mit** kell visszacsinálni, a harmadik azt, **miben**.

Ha ugyanazt a napot azóta más is átírta, gép nem tudja eldönteni, melyik a jó. A Git ilyenkor megáll, és téged kérdez. Az ütközések feloldásáról az ágaknál lesz szó.
"""
MISTAKES = [
    (
        "A régi állapotot tölti vissza, ezért a hibás commit óta készült változások is eltűnnek.",
        """
def visszavon(elozmeny, melyik):
    elotte, utana = elozmeny[melyik - 1], elozmeny[melyik]
    uj = dict(elozmeny[melyik])
    utkozes = []
    for nap in sorted(set(elotte) | set(utana)):
        if elotte.get(nap) == utana.get(nap):
            continue
        if uj.get(nap) != utana.get(nap):
            utkozes.append(nap)
        elif nap in elotte:
            uj[nap] = elotte[nap]
        else:
            del uj[nap]
    return uj, utkozes


print(visszavon($elozmeny, $melyik))
""",
    ),
    (
        "Azt a napot is visszaállítja, amelyet azóta más már átírt.",
        """
def visszavon(elozmeny, melyik):
    elotte, utana = elozmeny[melyik - 1], elozmeny[melyik]
    uj = dict(elozmeny[-1])
    utkozes = []
    for nap in sorted(set(elotte) | set(utana)):
        if elotte.get(nap) == utana.get(nap):
            continue
        if uj.get(nap) != utana.get(nap):
            utkozes.append(nap)
        if nap in elotte:
            uj[nap] = elotte[nap]
        else:
            uj.pop(nap, None)
    return uj, utkozes


print(visszavon($elozmeny, $melyik))
""",
    ),
    (
        "A hibás commitban felvett új napot nem törli.",
        """
def visszavon(elozmeny, melyik):
    elotte, utana = elozmeny[melyik - 1], elozmeny[melyik]
    uj = dict(elozmeny[-1])
    utkozes = []
    for nap in sorted(set(elotte) | set(utana)):
        if elotte.get(nap) == utana.get(nap):
            continue
        if uj.get(nap) != utana.get(nap):
            utkozes.append(nap)
        elif nap in elotte:
            uj[nap] = elotte[nap]
        else:
            pass
    return uj, utkozes


print(visszavon($elozmeny, $melyik))
""",
    ),
]


def make(rng):
    days = rng.sample(["hétfő", "kedd", "szerda", "csütörtök", "péntek", "szombat"], 4)
    t = rng.sample(["8:00", "9:00", "10:00", "14:00", "15:30", "17:00", "18:00"], 6)
    first = {days[0]: t[0], days[1]: t[1]}
    bad = {days[0]: t[2], days[1]: t[3], days[2]: t[4]}
    later = {**bad, days[3]: t[0]}
    if rng.random() < 0.5:
        later[days[1]] = t[5]
    history = [first, bad, later]
    if rng.random() < 0.5:
        history.insert(0, {days[0]: t[0]})
    return {"elozmeny": history, "melyik": len(history) - 2}


def cases(rng, v):
    calls = [
        (v["elozmeny"], v["melyik"]),
        ([{"a": "1"}, {"a": "2"}], 1),
        ([{"a": "1"}, {}, {"b": "1"}], 1),
        ([{}, {"a": "1", "b": "1"}, {"a": "2", "b": "1"}], 1),
        ([{"a": "1", "b": "1"}, {"a": "2", "b": "2"}, {"b": "2"}, {"b": "2", "c": "3"}], 1),
        ([{"a": "1"}, {"a": "1"}, {"a": "5"}], 1),
    ]
    return [{"call": f"visszavon({h!r}, {i})"} for h, i in calls]
