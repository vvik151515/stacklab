tetelek = ["kenyér", "tej", "alma"]
arak = [620, 380, 540]
osszeg = 0
for tetel in tetelek:
    ar = arak[0]
    print(f"{tetel}: {ar} Ft")
    osszeg += ar
print(f"Összesen: {osszeg} Ft")
