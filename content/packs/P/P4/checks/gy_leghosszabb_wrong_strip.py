darab = 0
hossz = 0
hanyadik = 0
while True:
    sor = input("> ").strip()
    if sor == "":
        break
    darab += 1
    if len(sor) > hossz:
        hossz = len(sor)
        hanyadik = darab
if darab == 0:
    print("Nincs szöveg.")
else:
    print(f"{darab} sor, a leghosszabb a {hanyadik}., {hossz} karakter")
