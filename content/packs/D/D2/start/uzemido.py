folder.write(
    "uzemido.py",
    '''"""Üzemidő olvasható alakban."""


def olvashato(masodperc):
    nap, maradek = divmod(masodperc, 86400)
    ora, maradek = divmod(maradek, 3600)
    perc = maradek // 60
    reszek = []
    if nap > 1:
        reszek.append(f"{nap} nap")
    if ora > 0:
        reszek.append(f"{ora} óra")
    if perc > 0:
        reszek.append(f"{perc} perc")
    return ", ".join(reszek)
''',
)
folder.write(
    "hibajelentes.txt",
    '''Kimutatás a szerverekről, két észrevétel.

1. Az a gép, amelyik pontosan egy napja fut, üres sorral jelenik meg.
   A 25 órája futó mellett csak annyi áll: 1 óra. Azt várnám: 1 nap, 1 óra.
2. Közvetlenül az újraindítás után, az első percben szintén üres a sor.
   Itt a "0 perc" volna a jó.

A 2 nap, 3 óra, 5 perc alakú sorokkal nincs baj.
''',
)
