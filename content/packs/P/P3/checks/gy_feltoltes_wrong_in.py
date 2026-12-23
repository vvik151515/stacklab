nev = input("Fájlnév: ").strip()
meret = input("Méret (MB): ").strip()
rendben = True
if " " in nev:
    print("- szóköz van a névben")
    rendben = False
if ".zip" not in nev.lower():
    print("- nem zip fájl")
    rendben = False
if not meret.isdecimal() or not 1 <= int(meret) <= 500:
    print("- hibás méret")
    rendben = False
if rendben:
    print("Feltölthető.")
