utvonal = input("Fájl: ").strip().lower()
datum = input("Dátum: ").strip().replace(".", "-")
fajl = utvonal[utvonal.rfind("/") + 1:]
pont = fajl.rfind(".")
print(f"Új hely: /archiv/{datum[:4]}/{fajl[:pont]}-{datum}{fajl[pont:]}")
