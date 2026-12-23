def takarit(berletek, ma):
    berletek = {nev: nap for nev, nap in berletek.items() if nap >= ma}
    return berletek


berletek = {"Anna": 120, "Béla": 45, "Csilla": 88, "Dóra": 30}
print(takarit(berletek, 88))
