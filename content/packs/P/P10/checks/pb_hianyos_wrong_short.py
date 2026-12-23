import csv

osszes = 0
with open("meroallas.csv", encoding="utf-8", newline="") as f:
    for szam, sor in enumerate(csv.DictReader(f), start=2):
        try:
            osszes += int(sor["allas"])
        except ValueError:
            print("Hibás sor:", szam)
print("Összesen:", osszes)
