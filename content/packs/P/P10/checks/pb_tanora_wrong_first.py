import json

with open("orarend.json", encoding="utf-8") as f:
    orarend = json.load(f)

orak = {}
for nap in orarend["napok"]:
    for ora in nap["orak"][:1]:
        orak[ora["tanar"]] = orak.get(ora["tanar"], 0) + 1
for tanar in sorted(orak):
    print(f"{tanar}: {orak[tanar]}")
