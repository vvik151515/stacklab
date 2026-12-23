import csv
import json

with open("pontok.json", encoding="utf-8") as f:
    pontok = json.load(f)

with open("fordulo.csv", encoding="utf-8", newline="") as f:
    for sor in csv.DictReader(f):
        csapat = sor["csapat"]
        pontok[csapat] = pontok.get(csapat, 0) + int(sor["pont"])

with open("pontok.json", "w", encoding="utf-8") as f:
    json.dump(pontok, f)

for csapat in sorted(pontok, key=lambda cs: (-pontok[cs], cs)):
    print(f"{csapat}. csapat: {pontok[csapat]} pont")
