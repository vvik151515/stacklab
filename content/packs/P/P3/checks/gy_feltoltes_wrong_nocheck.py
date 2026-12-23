nev = input("Fájlnév: ").strip()
meret = int(input("Méret (MB): "))
rendben = True
if " " in nev:
    print("- szóköz van a névben")
    rendben = False
if not nev.lower().endswith(".zip"):
    print("- nem zip fájl")
    rendben = False
if not 1 <= meret <= 500:
    print("- hibás méret")
    rendben = False
if rendben:
    print("Feltölthető.")
