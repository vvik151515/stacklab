def foglal(foglalt, sor, szek, nev):
    szabad = (sor, szek) not in foglalt
    foglalt[(sor, szek)] = nev
    return szabad


foglalt = {(1, 1): "Anna", (3, 5): "Béla"}
print(foglal(foglalt, 3, 5, "Csilla"))
