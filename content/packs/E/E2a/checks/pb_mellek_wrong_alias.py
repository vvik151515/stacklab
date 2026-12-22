def modosit(fuggveny, lista):
    masolat = lista
    fuggveny(masolat)
    return masolat != lista


print(modosit(lambda l: l.sort(), [3, 1, 2]), modosit(sorted, [3, 1, 2]))
