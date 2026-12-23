import json

szoveg = """{
  "nev": "Kék Kávézó",
  "nyitva": true,
  "asztalok": [4, 4, 2]
}"""
kavezo = json.loads(szoveg)
print(kavezo["nev"], sum(kavezo["asztalok"]), "szék")
