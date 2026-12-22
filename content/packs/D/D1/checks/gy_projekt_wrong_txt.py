folder.write("regi/pakolas_elso.py", """csomag = ["sátor", "hálózsák", "lámpa"]
print(f"{len(csomag)} dolog a listán:")
for targy in csomag:
    print("-", targy)""")
folder.write("pakolas.py.txt", """csomag = ["sátor", "hálózsák", "lámpa", "térkép"]
print(f"{len(csomag)} dolog a listán:")
for targy in csomag:
    print("-", targy)""")
folder.write("README.md", "# Túra\n\nKiírja, mit kell bepakolni.\n\nIndítás: python pakolas.py")
