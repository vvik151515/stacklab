utvonal = input("Fájl: ").strip().lower()
datum = input("Dátum: ").strip()[:10]
fajl = utvonal[utvonal.rfind("/") + 1:]
pont = fajl.rfind(".")
nev = f"{fajl[:pont]}-{datum}".replace(".", "-")
print(f"Új hely: /archiv/{datum[:4]}/{nev}{fajl[pont:]}")
