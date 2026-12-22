esemenyek = ["indul", "riasztás", "újraindul", "fut", "riasztás", "leáll", "indul", "riasztás", "újraindul"]
utana = {}
for elozo, kovetkezo in zip(esemenyek, esemenyek[1:]):
    if kovetkezo == "riasztás":
        utana[kovetkezo] = utana.get(kovetkezo, 0) + 1
print(utana)
