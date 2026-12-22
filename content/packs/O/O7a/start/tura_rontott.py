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
folder.commit("Kiírja a csomaglistát", "pakolas.py")
folder.commit("Leírja az indítást", "README.md")
folder.write("pakolas.py", """
csomag = ["sátor", "hálózsák", "lámpa", "térkép"]
for targy in csomag:
    print("-", targy)
""")
folder.commit("Térkép a listára")
folder.write("pakolas.py", """
csomag = ["sátor", "hálózsák", "lámpa", "térkép"]
print(f"{len(csomag)} dolog a listán:")
for targy in csomag:
    print("-", targy)
""")
folder.commit("Kiírja, hány dolog van a listán")
folder.write("README.md", """
# Túra

Kiírja, mit kell bepakolni.

Indítás: python pakolas.py

Új tárgy: írd a csomag lista végére.
""")
folder.commit("Leírja, hogyan bővíthető a lista")
folder.write("pakolas.py", """
csomag = ["sátor", "hálózsák", "lámpa", "térkép", "esőkabát"]
print(f"{len(csomag)} dolog a listán:")
for targy in csomag:
    print("-", targy)
""")
folder.commit("Esőkabát a listára")
folder.write("README.md", """
# Túra

Kiírja, mit kell bepakolni.

Indítás: python pakolas.py

Új tárgy: írd a csomag lista végére.

Kérdés: Annánál.
""")
folder.git("add", "README.md")
folder.write("pakolas.py", """
csomag = []
""")
