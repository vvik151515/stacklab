def karakter_bajtjai(karakter):
    """Egy karakter UTF-8 bájtjai."""
    kod = ord(karakter)
    if kod <= 0x7F:
        return [kod]
    if kod <= 0x7FF:
        return [0b11000000 | kod >> 6, 0b10000000 | kod & 0b111111]
    if kod <= 0xFFFF:
        return [
            0b11100000 | kod >> 12,
            0b10000000 | kod >> 6 & 0b111111,
            0b10000000 | kod & 0b111111,
        ]
    return [
        0b11110000 | kod >> 18,
        0b10000000 | kod >> 12 & 0b111111,
        0b10000000 | kod >> 6 & 0b111111,
        0b10000000 | kod & 0b111111,
    ]


def bajtok(szoveg):
    """A teljes szöveg UTF-8 bájtjai egy listában."""
    lista = []
    for karakter in szoveg:
        lista.append(karakter_bajtjai(karakter))
    return lista


def karakterek_szama(lista):
    """Minden karakternek pontosan egy olyan bájtja van, amely nem folytatás."""
    return sum([bajt >> 6 != 0b10 for bajt in lista])


for szoveg in ("A", "ő", "€", "😀"):
    print(szoveg, [f"{b:02X}" for b in karakter_bajtjai(szoveg)])
print(karakterek_szama(bajtok("Győr")))
