from datetime import datetime


def jelentes(sorok):
    kesz = []
    for sor in sorok:
        t = datetime.strptime(sor, "%Y-%M-%d %H:%m")
        kesz.append(t.strftime("%m.%d. %H:%M"))
    return kesz


for sor in jelentes(["2026-03-28 09:10"]):
    print(sor)
