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
folder.replace("etlap.py", '"limonádé": 790}', '"limonádé": 790, "tea": 450}')
folder.commit("Tea az étlapra")
folder.write("README.md", """
# Étlap

Kiszámolja egy rendelés végösszegét.

Indítás: python etlap.py

Új étel: az ARAK szótárba kell felvenni.
""")
folder.commit("Leírja, hogyan kell új ételt felvenni")
folder.replace("etlap.py", "SZERVIZ = 200", "SZERVIZ = 500")
folder.replace("etlap.py", "    osszeg = 0\n", "    osszeg = 0\n\n")
folder.commit("Szebb behúzás")
folder.replace("etlap.py", 'print("Összesen:", vegosszeg(["gulyás", "limonádé"]), "Ft")', 'RENDELES = ["gulyás", "limonádé"]\nprint("Összesen:", vegosszeg(RENDELES), "Ft")')
folder.commit("A rendelés külön változóban")
folder.write("README.md", """
# Étlap

Kiszámolja egy rendelés végösszegét.

Indítás: python etlap.py

Új étel: az ARAK szótárba kell felvenni.
A szervizdíj minden rendelésre egyszer jár.
""")
folder.commit("Leírja a szervizdíjat")
