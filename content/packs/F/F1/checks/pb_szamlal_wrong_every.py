LEMEZ = {"csavar": 12, "anya": 8, "alátét": 3}
rendelesek = ["csavar", "anya", "csavar"]
kozel = {}
lassu = 0


def ar(termek):
    global lassu
    lassu += 1
    if termek not in kozel:
        kozel[termek] = LEMEZ[termek]
    return kozel[termek]


osszeg = 0
for termek in rendelesek:
    osszeg += ar(termek)
print("Összesen:", osszeg)
print("Lassú olvasások:", lassu)
