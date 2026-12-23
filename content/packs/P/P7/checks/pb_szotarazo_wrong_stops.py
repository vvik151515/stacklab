szotar = {"alma": "apple", "körte": "pear", "szilva": "plum"}
while True:
    szo = input("Szó (üres: vége): ").lower()
    if szo not in szotar:
        if szo != "":
            print("nincs benne")
        break
    print(szotar[szo])
