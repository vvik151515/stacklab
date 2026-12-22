folder.write("pakolas.py", """
csomag = ["sátor", "hálózsák", "lámpa"]
for targy in csomag:
    print("-", targy)
""")
folder.write("README.md", """
# Túra

Kiírja, mit kell bepakolni.

Indítás: python pakolas.py
""")
folder.git("init", "-q")
folder.commit("Kiírja a csomaglistát")
folder.write("pakolas.py", """
csomag = ["sátor", "hálózsák", "lámpa", "térkép"]
for targy in csomag:
    print("-", targy)
""")
