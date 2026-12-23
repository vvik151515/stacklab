CIMEK = [
    "3C:52:82:0A:F1:07",
    "3c-52-82-0a-f1-07",
    "00:1A:2B:3C:4D:5E",
    "3C:52:82:0A:F1",
    "3C:52:82:OA:F1:07",
]


def egyseges(cim):
    egysegesen = cim.upper().replace("-", ":")
    if len(egysegesen) != 17 or "O" in egysegesen:
        raise ValueError(f"nem cím: {cim}")
    return egysegesen


kartyak = set()
for cim in CIMEK:
    try:
        kartyak.add(egyseges(cim))
    except ValueError as hiba:
        print("Hibás:", hiba)
print("Kártyák:", len(kartyak))
