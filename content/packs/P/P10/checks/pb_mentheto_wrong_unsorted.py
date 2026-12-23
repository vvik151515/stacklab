import json
from datetime import datetime


def szovegge(naplo):
    leirhato = {"mikor": naplo["mikor"].isoformat(), "latogatok": sorted(naplo["latogatok"], reverse=True)}
    return json.dumps(leirhato, ensure_ascii=False)


def vissza(szoveg):
    adat = json.loads(szoveg)
    return {"mikor": datetime.fromisoformat(adat["mikor"]), "latogatok": set(adat["latogatok"])}


naplo = {"mikor": datetime(2026, 5, 4, 18, 30), "latogatok": {"Cili", "Anna"}}
print(szovegge(naplo))
print(vissza(szovegge(naplo)) == naplo)
