import csv
import json

pontok = {}
with open("pontok.json", encoding="utf-8") as f:
    for csapat, pont in json.load(f).items():
        pontok[int(csapat)] = pont

with open("fordulo.csv", encoding="utf-8", newline="") as f:
    for sor in csv.DictReader(f):
        csapat = int(sor["csapat"])
        if csapat in pontok:
            pontok[csapat] += int(sor["pont"])

with open("pontok.json", "w", encoding="utf-8") as f:
    json.dump(pontok, f)

for csapat in sorted(pontok, key=lambda cs: (-pontok[cs], cs)):
    print(f"{csapat}. csapat: {pontok[csapat]} pont")
