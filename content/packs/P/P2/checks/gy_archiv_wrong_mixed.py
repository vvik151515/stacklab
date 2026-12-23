utvonal = input("Fájl: ").strip()
datum = input("Dátum: ").strip()
fajl = utvonal[utvonal.rfind("/") + 1:]
pont = utvonal.rfind(".")
print(f"Új név: {fajl[:pont]}-{datum}{fajl[pont:]}")
