darab = 0
hossz = 0
hanyadik = 0
while True:
    sor = input("> ")
    if sor == "":
        break
    if len(sor) > hossz:
        hossz = len(sor)
        hanyadik = darab
    darab += 1
if darab == 0:
    print("Nincs szöveg.")
else:
    print(f"{darab} sor, a leghosszabb a {hanyadik}., {hossz} karakter")
