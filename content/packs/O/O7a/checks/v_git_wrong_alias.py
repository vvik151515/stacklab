def futtat(lepesek):
    """(munkamappa, utolsó commit, üzenetek) a lépések után."""
    munka, elokeszitett, utolso, uzenetek = {}, {}, {}, []
    for lepes in lepesek:
        parancs, mi = lepes[0], lepes[1]
        if parancs == "ír":
            munka[mi] = lepes[2]
        elif parancs == "add":
            elokeszitett[mi] = munka[mi]
        elif parancs == "commit" and elokeszitett != utolso:
            utolso = elokeszitett
            uzenetek.append(mi)
        elif parancs == "restore":
            munka[mi] = elokeszitett[mi]
        elif parancs == "restore --staged" and mi in utolso:
            elokeszitett[mi] = utolso[mi]
        elif parancs == "restore --staged":
            elokeszitett.pop(mi, None)
    return munka, utolso, uzenetek

lepesek = [
    ("ír", "a.py", "1"), ("add", "a.py"), ("commit", "Első"),
    ("ír", "a.py", "2"), ("add", "a.py"), ("ír", "a.py", "3"),
    ("commit", "Második"), ("commit", "Üres"), ("restore", "a.py"),
]
print(futtat(lepesek[:7]))
print(futtat(lepesek))
