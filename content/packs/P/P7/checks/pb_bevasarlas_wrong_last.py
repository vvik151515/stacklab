arak = {"kenyér": 890, "tej": 450, "vaj": 1250}
kosar = {"tej": 3, "kenyér": 1}
osszeg = 0
for aru, darab in kosar.items():
    osszeg = arak[aru] * darab
print("Fizetendő:", osszeg, "Ft")
