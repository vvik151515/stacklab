utvonal = input("Fájl: ").strip()
datum = input("Dátum: ").strip().replace(".", "-")[:10]
fajl = utvonal[utvonal.rfind("/") + 1:]
pont = fajl.rfind(".")
print(f"Új hely: /archiv/{datum[:4]}/{fajl[:pont]}-{datum}{fajl[pont:]}")
