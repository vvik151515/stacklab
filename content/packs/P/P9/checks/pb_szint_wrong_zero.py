def darab(sor):
    try:
        nev, szoveg = sor.split(";")
        return int(szoveg)
    except ValueError:
        return 0


try:
    osszes = 0
    with open("leltar.txt", encoding="utf-8") as f:
        for sor in f:
            osszes += darab(sor)
    print("Összesen:", osszes)
except FileNotFoundError:
    print("Nincs leltar.txt.")
