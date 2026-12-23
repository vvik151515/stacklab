napok = 15
for nap in range(1, napok + 1):
    if nap % 15 == 0:
        print(f"{nap}. nap: frissítés, naplótörlés")
    elif nap % 3 == 0:
        print(f"{nap}. nap: frissítés")
    elif nap % 5 == 0:
        print(f"{nap}. nap: naplótörlés")
