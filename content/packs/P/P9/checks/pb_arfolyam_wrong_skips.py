sorok = []
try:
    with open("uj.txt", encoding="utf-8") as be:
        for sor in be:
            try:
                nev, ertek = sor.split(";")
                sorok.append(f"{nev}: {int(ertek)}")
            except ValueError:
                pass
except FileNotFoundError:
    print("A tegnapi árfolyam maradt.")
else:
    with open("arfolyam.txt", "w", encoding="utf-8") as ki:
        print("\n".join(sorok), file=ki)
    print("Frissítve.")
