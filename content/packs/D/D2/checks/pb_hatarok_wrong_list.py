def hatarok(kezdetek, legkisebb):
    ertekek = [legkisebb]
    for kezdet in kezdetek:
        ertekek.append(kezdet - 1)
        ertekek.append(kezdet)
    return sorted(ertek for ertek in ertekek if ertek >= legkisebb)


print(hatarok([6, 18, 65], 0))
