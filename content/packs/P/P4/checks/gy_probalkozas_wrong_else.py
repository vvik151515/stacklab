for proba in range(1, 4):
    szoveg = input(f"Port ({proba}. próba): ").strip()
    if szoveg.isdecimal() and 1 <= int(szoveg) <= 65535:
        port = int(szoveg)
        print(f"Elfogadva: {port}")
        break
    else:
        port = 0
        print("Túl sok hibás próbálkozás, kilépés.")
