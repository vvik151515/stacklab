import json

with open("orarend.json", encoding="utf-8") as f:
    orarend = json.load(f)

for nap in orarend["napok"]:
    orak = {}
    for ora in nap["orak"]:
        orak[ora["tanar"]] = orak.get(ora["tanar"], 0) + 1
for tanar in sorted(orak):
    print(f"{tanar}: {orak[tanar]}")
