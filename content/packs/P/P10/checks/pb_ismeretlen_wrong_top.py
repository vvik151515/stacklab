import json


def szabvanyos(adat):
    return json.dumps(dict(sorted(adat.items())), ensure_ascii=False)


egyik = {"port": 8080, "nev": "főoldal"}
masik = {"nev": "főoldal", "port": 8080}
print(szabvanyos(egyik) == szabvanyos(masik))
