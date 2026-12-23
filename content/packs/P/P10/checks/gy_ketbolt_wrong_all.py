import csv
import json


def a_arak(fajl):
    """termék -> ár a táblázatból"""
    with open(fajl, encoding="utf-8-sig", newline="") as f:
        return {sor["termek"].lower(): float(sor["ar"].replace(",", ".")) for sor in csv.DictReader(f, delimiter=";")}


def b_arak(fajl):
    """termék -> ár a JSON-fájlból"""
    with open(fajl, encoding="utf-8") as f:
        return {aru["nev"].lower(): aru["ar"] for aru in json.load(f)["aruk"]}


a = a_arak("a_bolt.csv")
b = b_arak("b_bolt.json")

for termek in sorted(set(a) & set(b)):
    if a[termek] == b[termek]:
        hol = "mindegy"
    elif a[termek] < b[termek]:
        hol = "A"
    else:
        hol = "B"
    print(f"{termek}: {hol}, {min(a[termek], b[termek]):.2f} Ft")

egyik = sorted(set(a) | set(b))
if egyik:
    print("Csak egy helyen:", ", ".join(egyik))
