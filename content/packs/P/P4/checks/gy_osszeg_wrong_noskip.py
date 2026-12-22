darab = 0
osszeg = 0
legnagyobb = 0
while True:
    szoveg = input("Foglalt hely GB-ban (üres: vége): ").strip()
    if szoveg == "":
        break
    szam = int(szoveg)
    darab += 1
    osszeg += szam
    if szam > legnagyobb:
        legnagyobb = szam
if darab == 0:
    print("Nem adtál meg lemezt.")
else:
    print(f"{darab} lemez, összesen {osszeg} GB, a legnagyobb {legnagyobb} GB")
