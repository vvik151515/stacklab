import csv

osszes = 0
with open("arak.csv", encoding="utf-8-sig", newline="") as f:
    for sor in csv.DictReader(f, delimiter=";"):
        ar = float(sor["ar"].replace(",", "."))
        print(int(sor["cikkszam"]), ar)
        osszes += ar
print(f"Összesen: {osszes:.2f}")
