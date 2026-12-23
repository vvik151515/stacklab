with open("rendszer.log", encoding="utf-8") as f:
    for sor in f:
        ido, gep, szint, uzenet = sor.rstrip("\n").split(" ", 3)
        if "HIBA" in sor:
            print(f"{gep}: {uzenet}")
