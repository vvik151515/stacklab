def legkisebb(elemek, hibas):
    i = 0
    while i < len(elemek):
        nelkule = elemek[:i] + elemek[i + 1:]
        if hibas(nelkule):
            elemek = nelkule
        else:
            i += 1
    return elemek


print(legkisebb([5, 8, 3, 9, 1], lambda lista: 8 in lista and 1 in lista))
