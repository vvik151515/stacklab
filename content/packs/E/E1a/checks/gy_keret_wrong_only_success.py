def legkisebb(elemek, hibas, keret=None):
    probak = 1
    if not hibas(elemek):
        return None, probak
    i = 0
    while i < len(elemek) and (keret is None or probak < keret):
        nelkule = elemek[:i] + elemek[i + 1 :]
        if hibas(nelkule):
            probak += 1
            elemek = nelkule
        else:
            i += 1
    return elemek, probak


def baj(lista):
    return 8 in lista and 1 in lista


print(legkisebb([5, 8, 3, 9, 1], baj))
print(legkisebb([5, 8, 3, 9, 1], baj, 3))
