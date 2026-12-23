osszes = 0
with open("futas.txt", encoding="utf-8") as f:
    szam = 0
    for sor in f:
        sor = sor.strip()
        if not sor:
            continue
        szam += 1
        reszek = sor.split(";")
        if len(reszek) != 2 or not reszek[1].isdecimal():
            print(f"{szam}. sor hibás: {sor}")
            continue
        osszes += int(reszek[1])
print("Összesen:", osszes, "km")
