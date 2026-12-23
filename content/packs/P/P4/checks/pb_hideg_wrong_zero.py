legkisebb = 0
while True:
    szoveg = input("Fok (üres: vége): ").strip()
    if szoveg == "":
        break
    fok = int(szoveg)
    if fok < legkisebb:
        legkisebb = fok
print(f"Leghidegebb: {legkisebb} fok")
