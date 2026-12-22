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
folder.write(".gitignore", """
*.log
__pycache__/
jelszo.txt
""")
folder.write("futas.log", """
09:00 indul
""")
folder.write("jelszo.txt", """
nemarulomel
""")
folder.write("__pycache__/pakolas.cpython-312.pyc", """
x
""")
