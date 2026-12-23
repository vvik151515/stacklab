def visszatero(naplo):
    lista = []
    for i in range(len(naplo)):
        for j in range(i):
            if naplo[i] == naplo[j] and naplo[i] not in lista:
                lista.append(naplo[i])
    return lista


ESETEK = [
    ([], []),
    (["A", "B", "A", "A"], ["A"]),
    (["A", "B", "B", "A"], ["B", "A"]),
]
