LEMEZ = {"csavar": 12, "anya": 8, "alátét": 3}
naplo = []


def ar_a_lemezrol(termek):
    naplo.append(termek)
    return LEMEZ[termek]


def vegosszeg(rendelesek):
    arak = {termek: ar_a_lemezrol(termek) for termek in set(rendelesek)}
    return sum(arak[termek] for termek in rendelesek)


print(vegosszeg(["csavar", "anya", "csavar"]))
