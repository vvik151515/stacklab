def foglal(foglalt, sor, szek, nev):
    if (sor, szek) in foglalt or (szek, sor) in foglalt:
        return False
    foglalt[(sor, szek)] = nev
    return True


foglalt = {(1, 1): "Anna", (3, 5): "Béla"}
print(foglal(foglalt, 3, 5, "Csilla"))
