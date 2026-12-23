def darab(sor):
    nev, szoveg = sor.split(";")
    return int(szoveg)


osszes = 0
with open("leltar.txt", encoding="utf-8") as f:
    for sor in f:
        try:
            osszes += darab(sor)
        except ValueError:
            print("Kihagyva:", sor.strip())
print("Összesen:", osszes)
