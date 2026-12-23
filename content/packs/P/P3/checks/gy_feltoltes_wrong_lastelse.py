nev = input("Fájlnév: ").strip()
meret = input("Méret (MB): ").strip()
if " " in nev:
    print("- szóköz van a névben")
if not nev.lower().endswith(".zip"):
    print("- nem zip fájl")
if not meret.isdecimal() or not 1 <= int(meret) <= 500:
    print("- hibás méret")
else:
    print("Feltölthető.")
