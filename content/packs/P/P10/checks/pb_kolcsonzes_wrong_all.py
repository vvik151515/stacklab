import collections
import csv

with open("kolcsonzesek.csv", encoding="utf-8", newline="") as f:
    kolcsonzesek = list(csv.DictReader(f))

darab = collections.Counter([k["cim"] for k in kolcsonzesek])
for cim, db in darab.most_common():
    print(f"{cim}: {db}")
