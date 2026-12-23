arak = {"kenyér": 890, "tej": 450, "vaj": 1250}
kosar = {"tej": 3, "kenyér": 1}
print(f"Fizetendő: {sum(ar * kosar.get(aru, 0) for aru, ar in arak.items())} Ft")
