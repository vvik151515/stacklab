def darab(sor):
    nev, szoveg = sor.split(";")
    return int(szoveg)


osszes = 0
try:
    with open("leltar.txt", encoding="utf-8") as f:
        for sor in f:
            osszes += darab(sor)
except ValueError:
    print("Kihagyva:", sor.strip())
    print("Összesen:", osszes)
except FileNotFoundError:
    print("Nincs leltar.txt.")
else:
    print("Összesen:", osszes)
