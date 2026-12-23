utvonal = input("Fájl: ").strip()
datum = input("Dátum: ").strip()
fajl = utvonal[utvonal.rfind("/") + 1:]
print(f"Új név: {fajl[:-4]}-{datum}{fajl[-4:]}")
