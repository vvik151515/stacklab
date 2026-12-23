mondat = input("Mi történt? ")
with open("naplo.txt", "a", encoding="utf-8") as f:
    if mondat:
        f.write(mondat + "\n")
