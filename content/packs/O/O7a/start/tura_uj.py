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
