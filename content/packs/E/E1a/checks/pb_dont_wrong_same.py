def donto(a, b, bemenetek):
    for bemenet in bemenetek:
        if a(bemenet) == b(bemenet):
            return bemenet
    return None


szoveg = lambda idok: sorted(idok)
hossz = lambda idok: sorted(idok, key=len)
print(donto(szoveg, hossz, [["1:10", "1:20"], ["9:58", "9:59"], ["10:02", "9:58"], ["2:00", "10:00"]]))
