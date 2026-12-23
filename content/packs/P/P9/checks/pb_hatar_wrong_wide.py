try:
    with open("letszam.txt", encoding="utf-8") as f:
        letszamok = [int(sor) for sor in f]
    print(f"Átlag: {sum(letszamok) / len(letszamok):.1f}")
except FileNotFoundError:
    raise SystemExit("Nincs letszam.txt.")
except Exception:
    raise SystemExit("A letszam.txt üres.")
