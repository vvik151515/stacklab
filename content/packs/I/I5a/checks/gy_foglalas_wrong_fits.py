def ultet(csoportok, helyek):
    leultek = []
    for nev, letszam in csoportok:
        if letszam > 6:
            continue
        if letszam <= helyek:
            leultek.append(nev)
            helyek -= letszam
    return leultek or None


print(ultet([("Kék", 6), ("Zöld", 4), ("Piros", 3)], 11))
print(ultet([("Kék", 4)], 4))
