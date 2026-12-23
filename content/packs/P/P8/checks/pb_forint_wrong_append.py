with open("arlista.txt", encoding="utf-8") as be, open("arlista_uj.txt", "a", encoding="utf-8") as ki:
    for sor in be:
        nev, ar = sor.rstrip("\n").split(";")
        ki.write(f"{nev};{round(int(ar) * 1.1)}\n")
