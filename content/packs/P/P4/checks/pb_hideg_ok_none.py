legkisebb = ""
while True:
    szoveg = input("Fok (üres: vége): ").strip()
    if szoveg == "":
        break
    fok = int(szoveg)
    if legkisebb == "" or fok < legkisebb:
        legkisebb = fok
print(f"Leghidegebb: {legkisebb} fok")
