def idegenek(szoveg):
    return [f"U+{ord(k):04X}" for k in szoveg if ord(k) > 128]
