def modosit(fuggveny, lista):
    masolat = list(lista)
    fuggveny(lista)
    return masolat != lista


print(modosit(lambda l: l.sort(), [3, 1, 2]), modosit(sorted, [3, 1, 2]))
