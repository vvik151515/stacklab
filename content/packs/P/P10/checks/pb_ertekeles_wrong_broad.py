filmek = [
    {"cim": "Csillagpor", "velemenyek": [{"szoveg": "Kétszer is megnéztem.", "pont": 9}]},
    {"cim": "Hosszú út", "velemenyek": []},
    {"cim": "Néma tó", "velemenyek": None},
    {"cim": "Kék óra"},
]


def elso_velemeny(film):
    try:
        return film["velemenyek"][0]["szoveg"]
    except (KeyError, IndexError, TypeError):
        return "(nincs vélemény)"


for film in filmek:
    print(f"{film['cim']}: {elso_velemeny(film)}")
