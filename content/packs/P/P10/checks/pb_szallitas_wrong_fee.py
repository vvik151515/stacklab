import tomllib

with open("bolt.toml", "rb") as f:
    szallitas = tomllib.load(f)["szallitas"]

kosarak = [12000, 15000, 31500]
for ertek in kosarak:
    if ertek >= szallitas["ingyenes_felett"]:
        dij = 0
    else:
        dij = 1490
    print(f"{ertek} Ft + {dij} Ft szállítás")
