talalat = "Nincs cserekérés."
with open("uzenetek.txt", encoding="utf-8") as f:
    for szam, sor in enumerate(f, start=1):
        if "csere" in sor:
            talalat = f"{szam}. üzenet: {sor.strip()}"
print(talalat)
