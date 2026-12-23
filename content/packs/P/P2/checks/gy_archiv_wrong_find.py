utvonal = input("Fájl: ").strip()
datum = input("Dátum: ").strip()
fajl = utvonal[utvonal.rfind("/") + 1:]
pont = fajl.find(".")
print(f"Új név: {fajl[:pont]}-{datum}{fajl[pont:]}")
