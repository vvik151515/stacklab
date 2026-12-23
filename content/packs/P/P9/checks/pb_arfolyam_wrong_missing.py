from pathlib import Path

if Path("uj.txt").exists():
    with open("arfolyam.txt", "w", encoding="utf-8") as ki:
        with open("uj.txt", encoding="utf-8") as be:
            try:
                for sor in be:
                    nev, ertek = sor.split(";")
                    print(f"{nev}: {int(ertek)}", file=ki)
                print("Frissítve.")
            except ValueError:
                print("A tegnapi árfolyam maradt.")
else:
    print("A tegnapi árfolyam maradt.")
