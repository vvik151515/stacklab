def modosit(fuggveny, lista):
    masolat = list(lista)
    fuggveny(masolat)
    return len(masolat) != len(lista)


print(modosit(lambda l: l.sort(), [3, 1, 2]), modosit(sorted, [3, 1, 2]))
