CIMEK = [
    "3C:52:82:0A:F1:07",
    "3c-52-82-0a-f1-07",
    "00:1A:2B:3C:4D:5E",
    "3C:52:82:0A:F1",
    "3C:52:82:OA:F1:07",
]


def egyseges(cim):
    if "-" in cim and ":" in cim:
        raise ValueError(f"kétféle elválasztó: {cim}")
    bajtok = cim.replace("-", ":").split(":")
    kesz = []
    for bajt in bajtok:
        if len(bajt) != 2 or not bajt.isalnum():
            raise ValueError(f"{bajt!r} nem bájt: {cim}")
        try:
            kesz.append(f"{int(bajt, 16):02X}")
        except ValueError:
            raise ValueError(f"{bajt!r} nem bájt: {cim}") from None
    if len(kesz) != 6:
        raise ValueError(f"hat bájt kell: {cim}")
    return ":".join(kesz)


kartyak = set()
for cim in CIMEK:
    try:
        kartyak.add(egyseges(cim))
    except ValueError as hiba:
        print("Hibás:", hiba)
print("Kártyák:", len(kartyak))
