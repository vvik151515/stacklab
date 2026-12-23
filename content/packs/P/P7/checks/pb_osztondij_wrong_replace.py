def jelol(diakok, hatar):
    for diak in diakok:
        diak = {"nev": diak["nev"], "atlag": diak["atlag"], "osztondij": diak["atlag"] >= hatar}


diakok = [{"nev": "Anna", "atlag": 4.8}, {"nev": "Béla", "atlag": 3.9}]
jelol(diakok, 4.5)
print(diakok)
