def visszatero(naplo):
    darab = {}
    for rendszam in naplo:
        darab[rendszam] = darab.get(rendszam, 0) + 1
    return [rendszam for rendszam in darab if darab[rendszam] > 1]


ESETEK = [
    ([], []),
    (["A", "B", "A", "A"], ["A"]),
    (["A", "B", "B", "A"], ["B", "A"]),
]
