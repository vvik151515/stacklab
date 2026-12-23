LEMEZ = {"csavar": 12, "anya": 8, "alátét": 3}
naplo = []


def ar_a_lemezrol(termek):
    naplo.append(termek)
    return LEMEZ[termek]


def vegosszeg(rendelesek):
    arak = {}
    osszeg = 0
    for termek in rendelesek:
        if termek not in arak:
            arak[termek] = ar_a_lemezrol(termek)
            osszeg += arak[termek]
    return osszeg
