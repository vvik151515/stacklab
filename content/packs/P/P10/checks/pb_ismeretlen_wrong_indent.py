import json


def szabvanyos(adat):
    return json.dumps(adat, sort_keys=True, ensure_ascii=False, indent=2)


egyik = {"port": 8080, "nev": "főoldal"}
masik = {"nev": "főoldal", "port": 8080}
print(szabvanyos(egyik) == szabvanyos(masik))
