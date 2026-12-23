mondat = input("Mi történt? ")
if mondat:
    with open("naplo.txt", "w", encoding="utf-8") as f:
        f.write(mondat + "\n")
