def aktivak(szerverek, karbantartas):
    eredmeny = szerverek[:]
    for nev in eredmeny:
        if nev in karbantartas:
            eredmeny.remove(nev)
    return eredmeny


osszes = ["web01", "web02", "db01", "mail01"]
print("Aktív:", aktivak(osszes, ["web01", "web02"]))
print("Összes szerver:", len(osszes))
