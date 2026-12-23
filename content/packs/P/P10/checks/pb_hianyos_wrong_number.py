import csv

osszes = 0
with open("meroallas.csv", encoding="utf-8", newline="") as f:
    for szam, sor in enumerate(csv.DictReader(f), start=1):
        if None in sor or None in sor.values():
            print("Hibás sor:", szam)
            continue
        try:
            osszes += int(sor["allas"])
        except ValueError:
            print("Hibás sor:", szam)
print("Összesen:", osszes)
