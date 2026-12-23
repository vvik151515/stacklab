while True:
    szoveg = input("Fok (üres: vége): ").strip()
    if szoveg == "":
        break
    fok = int(szoveg)
print(f"Leghidegebb: {fok} fok")
