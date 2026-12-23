import csv

nyertesek = [
    {"varos": "Győr", "nev": "Kiss Anna", "nyeremeny": 5000},
    {"varos": "Pécs; Kertváros", "nev": 'Nagy "Bumba" Béla', "nyeremeny": 20000},
    {"varos": "Eger", "nev": "Varga Cili", "nyeremeny": 8000},
]
with open("nyertesek.csv", "w", encoding="utf-8", newline="\r\n") as f:
    iro = csv.DictWriter(f, fieldnames=["nev", "varos", "nyeremeny"], delimiter=";")
    iro.writeheader()
    for nyertes in sorted(nyertesek, key=lambda ny: -ny["nyeremeny"]):
        iro.writerow(nyertes)
