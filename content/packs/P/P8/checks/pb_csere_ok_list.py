with open("uzenetek.txt", encoding="utf-8") as f:
    sorok = [sor.strip() for sor in f]


def elso(sorok):
    for szam, sor in enumerate(sorok, start=1):
        if "csere" in sor:
            return f"{szam}. üzenet: {sor}"
    return "Nincs cserekérés."


print(elso(sorok))
