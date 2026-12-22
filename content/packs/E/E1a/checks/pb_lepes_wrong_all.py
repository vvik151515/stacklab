def elso_elteres(lepesek, bemenet, vartak):
    ertek = bemenet
    hol = None
    for sorszam, (lepes, vart) in enumerate(zip(lepesek, vartak), 1):
        ertek = lepes(ertek)
        if ertek != vart:
            hol = min(hol or sorszam, sorszam)
    return hol


LEPESEK = [lambda s: s.split(";"), lambda lista: sorted(lista), lambda lista: lista[0]]
print(elso_elteres(LEPESEK, "10;9;30", [["10", "9", "30"], ["9", "10", "30"], "9"]))
