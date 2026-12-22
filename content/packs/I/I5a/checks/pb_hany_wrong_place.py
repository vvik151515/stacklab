def elteres(uzenet):
    szavak = uzenet.split()
    vart = int(szavak[2])
    kapott = int(szavak[szavak.index("got") + 1])
    return kapott - vart


print(elteres("divmod expected 2 arguments, got 3"))
print(elteres("sorted expected 1 argument, got 4"))
