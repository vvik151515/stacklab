def kimarad(munka, elokeszitett):
    return sorted(nev for nev, szoveg in munka.items() if elokeszitett.get(nev, "") != szoveg)


print(kimarad({"a.py": "új", "b.py": "x", "c.py": "y"}, {"a.py": "régi", "b.py": "x"}))
