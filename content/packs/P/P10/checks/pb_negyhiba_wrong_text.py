import json

szoveg = """{
  "nev": "Kék Kávézó",
  "nyitva": "True",
  "asztalok": [4, 4, 2],
  "wifi": null
}"""
kavezo = json.loads(szoveg)
print(kavezo["nev"], sum(kavezo["asztalok"]), "szék")
