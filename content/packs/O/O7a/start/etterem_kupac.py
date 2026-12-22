folder.write("etlap.py", """
ARAK = {"gulyás": 1990, "limonádé": 790}
SZERVIZ = 200


def vegosszeg(tetelek):
    osszeg = 0
    for nev in tetelek:
        osszeg += ARAK[nev]
    return osszeg + SZERVIZ


print("Összesen:", vegosszeg(["gulyás", "limonádé"]), "Ft")
""")
folder.write("README.md", """
# Étlap

Kiszámolja egy rendelés végösszegét.

Indítás: python etlap.py
""")
folder.git("init", "-q")
folder.commit("Kiszámolja a végösszeget")
folder.replace("etlap.py", "1990", "2190")
folder.write("README.md", """
# Étlap

Kiszámolja egy rendelés végösszegét.

Indítás: python etlap.py

Új étel: az ARAK szótárba kell felvenni.
""")
folder.write("futas.log", """
12:01 Összesen: 2980 Ft
12:04 Összesen: 3180 Ft
""")
folder.write("jelszo.txt", """
konyha1234
""")
