def idegenek(szoveg):
    return [f"U+{ord(k):X}" for k in szoveg if ord(k) >= 128]
