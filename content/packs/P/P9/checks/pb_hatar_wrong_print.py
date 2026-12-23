try:
    with open("letszam.txt", encoding="utf-8") as f:
        letszamok = [int(sor) for sor in f]
except FileNotFoundError:
    print("Nincs letszam.txt.")
else:
    if letszamok:
        print(f"Átlag: {sum(letszamok) / len(letszamok):.1f}")
    else:
        print("A letszam.txt üres.")
