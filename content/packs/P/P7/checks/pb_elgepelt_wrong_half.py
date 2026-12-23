def szabad_helyek(szoba):
    return szoba.get("ferohely", 0) - szoba["foglalt"]


print("Szabad:", szabad_helyek({"szam": 214, "ferohely": 3, "foglalt": 2}))
