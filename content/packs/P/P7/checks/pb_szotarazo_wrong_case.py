szotar = {"alma": "apple", "körte": "pear", "szilva": "plum"}
while True:
    szo = input("Szó (üres: vége): ")
    if szo == "":
        break
    print(szotar.get(szo, "nincs benne"))
