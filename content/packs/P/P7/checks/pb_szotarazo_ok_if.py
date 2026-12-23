szotar = {"alma": "apple", "körte": "pear", "szilva": "plum"}
szo = input("Melyik szót keresed? ")
while szo:
    if szo.lower() in szotar:
        print(szo, "=", szotar[szo.lower()])
    else:
        print("nincs benne")
    szo = input("Melyik szót keresed? ")
