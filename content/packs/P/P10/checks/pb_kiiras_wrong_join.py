nyertesek = [
    {"varos": "Győr", "nev": "Kiss Anna", "nyeremeny": 5000},
    {"varos": "Pécs; Kertváros", "nev": 'Nagy "Bumba" Béla', "nyeremeny": 20000},
    {"varos": "Eger", "nev": "Varga Cili", "nyeremeny": 8000},
]
with open("nyertesek.csv", "w", encoding="utf-8", newline="\n") as f:
    print("nev;varos;nyeremeny", file=f)
    for ny in sorted(nyertesek, key=lambda ny: -ny["nyeremeny"]):
        print(ny["nev"], ny["varos"], ny["nyeremeny"], sep=";", file=f)
