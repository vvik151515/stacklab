with open("adatok/homerseklet.txt", encoding="utf-8") as f:
    elso = f.readline()
    darab = 0
    for sor in f:
        darab += 1
print("Mérések száma:", darab)
