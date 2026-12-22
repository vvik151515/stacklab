def ellenpelda(kapott, jo, bemenetek):
    talalat = None
    for bemenet in bemenetek:
        if kapott(bemenet) != jo(bemenet):
            talalat = bemenet
    return talalat


kapott = lambda ev: ev % 4 == 0 and ev % 100 != 0
jo = lambda ev: ev % 4 == 0 and (ev % 100 != 0 or ev % 400 == 0)
print(ellenpelda(kapott, jo, range(1901, 2100)))
