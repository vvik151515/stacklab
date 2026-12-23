from datetime import datetime


def jelentes(sorok):
    kesz = []
    for sor in sorok:
        t = datetime.strptime(sor, "%Y-%m-%d %H:%M")
        kesz.append(t.strftime("%M.%d. %H:%M"))
    return kesz


for sor in jelentes(["2026-03-28 08:00", "2026-03-28 08:25", "2026-03-28 09:10"]):
    print(sor)
