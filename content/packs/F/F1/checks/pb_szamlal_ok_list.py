LEMEZ = {"csavar": 12, "anya": 8, "alátét": 3}
rendelesek = ["csavar", "anya", "csavar"]
kozel = {}
lassuk = []


def ar(termek):
    if termek not in kozel:
        kozel[termek] = LEMEZ[termek]
        lassuk.append(termek)
    return kozel[termek]


osszeg = 0
for termek in rendelesek:
    osszeg += ar(termek)
print("Összesen:", osszeg)
print("Lassú olvasások:", len(lassuk))
