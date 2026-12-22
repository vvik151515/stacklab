def donto(a, b, bemenetek):
    talalat = None
    for bemenet in bemenetek:
        if a(bemenet) != b(bemenet):
            talalat = bemenet
    return talalat


szoveg = lambda idok: sorted(idok)
hossz = lambda idok: sorted(idok, key=len)
print(donto(szoveg, hossz, [["1:10", "1:20"], ["9:58", "9:59"], ["10:02", "9:58"], ["2:00", "10:00"]]))
