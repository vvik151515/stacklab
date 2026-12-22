def aktivak(szerverek, karbantartas):
    for nev in szerverek[:]:
        if nev in karbantartas:
            szerverek.remove(nev)
    return szerverek


osszes = ["web01", "web02", "db01", "mail01"]
print("Aktív:", aktivak(osszes, ["web01", "web02"]))
print("Összes szerver:", len(osszes))
