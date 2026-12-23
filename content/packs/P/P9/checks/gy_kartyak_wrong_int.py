CIMEK = [
    "3C:52:82:0A:F1:07",
    "3c-52-82-0a-f1-07",
    "00:1A:2B:3C:4D:5E",
    "3C:52:82:0A:F1",
    "3C:52:82:OA:F1:07",
]


def egyseges(cim):
    bajtok = cim.upper().replace("-", ":").split(":")
    if len(bajtok) != 6 or any(len(bajt) != 2 for bajt in bajtok):
        raise ValueError(f"nem cím: {cim}")
    for bajt in bajtok:
        try:
            int(bajt, 16)
        except ValueError:
            raise ValueError(f"nem cím: {cim}") from None
    return ":".join(bajtok)


kartyak = set()
for cim in CIMEK:
    try:
        kartyak.add(egyseges(cim))
    except ValueError as hiba:
        print("Hibás:", hiba)
print("Kártyák:", len(kartyak))
