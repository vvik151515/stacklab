terheles1 = 40
terheles2 = 55
terheles3 = 70
atlag = (terheles1 + terheles2 + terheles3) / 3

meret_gb = 500
foglalt_gb = 365
szazalek = foglalt_gb / meret_gb * 100
foglalt_gb += 25

print("Átlagos CPU-terhelés:", atlag, "%")
print("Lemezfoglaltság:", szazalek, "%")
