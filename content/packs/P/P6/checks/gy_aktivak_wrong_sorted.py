def aktivak(szerverek, karbantartas):
    return sorted([nev for nev in szerverek if nev not in karbantartas])


osszes = ["web01", "web02", "db01", "mail01"]
print("Aktív:", aktivak(osszes, ["web01", "web02"]))
print("Összes szerver:", len(osszes))
