utvonal = input("Fájl: ").strip().lower()
nyers = input("Dátum: ").strip()
ev = nyers[:4]
ho = nyers[5:7]
nap = nyers[8:10]
perjel = utvonal.rfind("/")
pont = utvonal.rfind(".")
print(f"Új hely: /archiv/{ev}/{utvonal[perjel + 1:pont]}-{ev}-{ho}-{nap}{utvonal[pont:]}")
