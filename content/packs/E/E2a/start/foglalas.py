folder.write(
    "keres.md",
    '''# Kérés

Egy zenekari próbateremről kell megmondani, mikor foglalt.

Írj `osszevon(foglalasok)` függvényt. A bemenet egy lista, benne
(kezdet, vég) párok egész órákban; a kezdet mindig kisebb, mint a vég.
A foglalások bármilyen sorrendben jöhetnek.

Az eredmény a foglalt időszakok új listája, kezdet szerint növekvő sorrendben.
Ami átfedi egymást, az egyetlen időszak. Az is, ami éppen egymásba ér:
9-től 10-ig és 10-től 11-ig együtt 9-től 11-ig foglalt.

A kapott listát a program máshol is használja, ezért az ne változzon meg.
Ha nincs foglalás, az eredmény üres lista.
''',
)
folder.write(
    "valasz.md",
    '''# A kapott válasz

A függvény kezdés szerint rendezi a foglalásokat, majd végigmegy rajtuk, és
összevonja az egymást átfedő vagy egymásba érő időszakokat. Az eredeti listát
nem módosítja. A megoldás minden lehetséges bemenetre helyes eredményt ad.
''',
)
folder.write(
    "foglalas.py",
    '''def osszevon(foglalasok):
    foglalasok.sort()
    eredmeny = []
    for kezdet, veg in foglalasok:
        if eredmeny and kezdet < eredmeny[-1][1]:
            eredmeny[-1] = (eredmeny[-1][0], veg)
        else:
            eredmeny.append((kezdet, veg))
    return eredmeny
''',
)
