def hatarok(kezdetek, legkisebb):
    ertekek = {legkisebb}
    for kezdet in kezdetek:
        ertekek.add(kezdet + 1)
        ertekek.add(kezdet)
    return sorted(ertek for ertek in ertekek if ertek >= legkisebb)


print(hatarok([6, 18, 65], 0))
