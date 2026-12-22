def elteres(uzenet):
    szavak = uzenet.split()
    vart = int(szavak[szavak.index("expected") + 1])
    kapott = int(szavak[szavak.index("got") + 1])
    return abs(kapott - vart)


print(elteres("divmod expected 2 arguments, got 3"))
print(elteres("sorted expected 1 argument, got 4"))
