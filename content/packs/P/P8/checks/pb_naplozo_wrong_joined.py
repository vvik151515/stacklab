mondat = input("Mi történt? ")
if mondat:
    with open("naplo.txt", "a", encoding="utf-8") as f:
        f.write(mondat)
