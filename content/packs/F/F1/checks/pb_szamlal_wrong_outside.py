LEMEZ = {"csavar": 12, "anya": 8, "alátét": 3}
rendelesek = ["csavar", "anya", "csavar"]
kozel = {}
lassu = 0


def ar(termek):
    lassu = 0
    if termek not in kozel:
        kozel[termek] = LEMEZ[termek]
        lassu += 1
    return kozel[termek]


osszeg = 0
for termek in rendelesek:
    osszeg += ar(termek)
print("Összesen:", osszeg)
print("Lassú olvasások:", lassu)
