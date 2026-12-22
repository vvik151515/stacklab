folder.write("pakolas.py", """csomag = ["sátor", "hálózsák", "lámpa"]
print(f"{len(csomag)} dolog a listán:")
for targy in csomag:
    print("-", targy)""")
folder.write("README.md", "# Pakolas\nKiirja, mit kell bepakolni egy turara.\nInditas: python pakolas.py")
folder.write("regi/pakolas_elso.py", 'print("sátor")')
