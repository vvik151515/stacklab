def takarit(berletek, ma):
    for nev in list(berletek):
        if berletek[nev] <= ma:
            del berletek[nev]


berletek = {"Anna": 120, "Béla": 45, "Csilla": 88, "Dóra": 30}
takarit(berletek, 88)
print(berletek)
