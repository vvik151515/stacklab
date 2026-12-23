def takarit(berletek, ma):
    lejart = [nev for nev, nap in berletek.items() if nap < ma]
    for nev in lejart:
        berletek.pop(nev)


berletek = {"Anna": 120, "Béla": 45, "Csilla": 88, "Dóra": 30}
takarit(berletek, 88)
print(berletek)
