osszes = 0
with open("futas.txt", encoding="utf-8") as f:
    for szam, sor in enumerate(f, start=1):
        reszek = sor.strip().split(";")
        if len(reszek) == 2 and reszek[1].isdecimal():
            osszes += int(reszek[1])
        else:
            print(f"{szam}. sor hibás: {sor.strip()}")
print("Összesen:", osszes, "km")
