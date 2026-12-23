try:
    with open("letszam.txt", encoding="utf-8") as f:
        letszamok = [int(sor) for sor in f]
    atlag = sum(letszamok) / len(letszamok)
except FileNotFoundError:
    raise SystemExit("Nincs letszam.txt.")
except ZeroDivisionError:
    raise SystemExit("A letszam.txt üres.")
print(f"Átlag: {atlag:.1f}")
