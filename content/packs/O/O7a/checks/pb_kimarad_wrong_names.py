def kimarad(munka, elokeszitett):
    return sorted(nev for nev, szoveg in munka.items() if nev not in elokeszitett)


print(kimarad({"a.py": "új", "b.py": "x", "c.py": "y"}, {"a.py": "régi", "b.py": "x"}))
