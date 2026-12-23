with open("uzenetek.txt", encoding="utf-8") as f:
    for szam, sor in enumerate(f):
        if "csere" in sor:
            print(f"{szam}. üzenet: {sor.strip()}")
            break
    else:
        print("Nincs cserekérés.")
