filmek = [
    {"cim": "Csillagpor", "velemenyek": [{"szoveg": "Kétszer is megnéztem.", "pont": 9}]},
    {"cim": "Hosszú út", "velemenyek": []},
    {"cim": "Néma tó", "velemenyek": None},
    {"cim": "Kék óra"},
]


def elso_velemeny(film):
    velemenyek = film.get("velemenyek", [])
    if velemenyek == []:
        return "(nincs vélemény)"
    return velemenyek[0]["szoveg"]


for film in filmek:
    print(f"{film['cim']}: {elso_velemeny(film)}")
