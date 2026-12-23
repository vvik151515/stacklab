import csv

darab = {}
with open("kolcsonzesek.csv", encoding="utf-8", newline="") as f:
    for sor in csv.DictReader(f):
        darab[sor["cim"]] = darab.get(sor["cim"], 0) + 1

sorrend = sorted(darab, key=lambda cim: (-darab[cim], cim))
for cim in sorrend[:3]:
    print(f"{cim}: {darab[cim]}")
