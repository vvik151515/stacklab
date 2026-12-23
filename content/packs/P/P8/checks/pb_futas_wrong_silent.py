osszes = 0
with open("futas.txt", encoding="utf-8") as f:
    for sor in f:
        reszek = sor.strip().split(";")
        if len(reszek) == 2 and reszek[1].isdecimal():
            osszes += int(reszek[1])
print("Összesen:", osszes, "km")
