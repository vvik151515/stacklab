with open("adatok/homerseklet.txt", encoding="utf-8") as f:
    print("Mérések száma:", len(f.read().splitlines()))
