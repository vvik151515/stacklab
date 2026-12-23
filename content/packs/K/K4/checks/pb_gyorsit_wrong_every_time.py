def visszatero(naplo):
    darab = {}
    lista = []
    for rendszam in naplo:
        darab[rendszam] = darab.get(rendszam, 0) + 1
        if darab[rendszam] > 1:
            lista.append(rendszam)
    return lista


ESETEK = [
    ([], []),
    (["A", "B", "A", "A"], ["A"]),
    (["A", "B", "B", "A"], ["B", "A"]),
]
