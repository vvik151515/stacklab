def jelol(diakok, hatar):
    for diak in diakok:
        if diak["atlag"] >= hatar:
            diak["osztondij"] = True
        else:
            diak["osztondij"] = False


diakok = [{"nev": "Anna", "atlag": 4.8}, {"nev": "Béla", "atlag": 3.9}]
jelol(diakok, 4.5)
print(diakok)
