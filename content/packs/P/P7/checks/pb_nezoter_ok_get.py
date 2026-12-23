def foglal(foglalt, sor, szek, nev):
    hely = (sor, szek)
    szabad = foglalt.get(hely) is None
    if szabad:
        foglalt[hely] = nev
    return szabad


foglalt = {(1, 1): "Anna", (3, 5): "Béla"}
print(foglal(foglalt, 3, 5, "Csilla"))
print(foglal(foglalt, 5, 3, "Csilla"))
print(foglalt)
