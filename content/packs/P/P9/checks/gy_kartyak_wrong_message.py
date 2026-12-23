CIMEK = [
    "3C:52:82:0A:F1:07",
    "3c-52-82-0a-f1-07",
    "00:1A:2B:3C:4D:5E",
    "3C:52:82:0A:F1",
    "3C:52:82:OA:F1:07",
]


def egyseges(cim):
    jel = "-" if "-" in cim else ":"
    bajtok = cim.upper().split(jel)
    if len(bajtok) != 6:
        raise ValueError("rossz cím")
    for bajt in bajtok:
        if len(bajt) != 2 or any(jegy not in "0123456789ABCDEF" for jegy in bajt):
            raise ValueError("rossz cím")
    return ":".join(bajtok)


kartyak = set()
for cim in CIMEK:
    try:
        kartyak.add(egyseges(cim))
    except ValueError as hiba:
        print("Hibás:", hiba)
print("Kártyák:", len(kartyak))
