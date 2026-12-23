with open("rendszer.log", encoding="utf-8") as f:
    for sor in f:
        mezok = sor.rstrip("\n").split(" ")
        if mezok[2] == "HIBA":
            print(f"{mezok[1]}: {mezok[3]}")
