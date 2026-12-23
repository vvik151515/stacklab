def idegenek(szoveg):
    talalt = []
    for k in szoveg:
        kod = f"U+{ord(k):04X}"
        if ord(k) >= 128 and kod not in talalt:
            talalt.append(kod)
    return talalt
