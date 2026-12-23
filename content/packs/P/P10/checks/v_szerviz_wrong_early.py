import csv
import json
import tomllib

ALAP = {"oradij": 6000, "kedvezmeny": {"hatar": 20000, "szazalek": 10}}


def beallitasok(fajl):
    """(beállítások, ismeretlen kulcsok); hiányzó fájlnál az alapértékek."""
    try:
        with open(fajl, "rb") as f:
            sajat = tomllib.load(f)
    except FileNotFoundError:
        sajat = {}
    kesz = {"oradij": sajat.get("oradij", ALAP["oradij"]), "kedvezmeny": dict(ALAP["kedvezmeny"])}
    kesz["kedvezmeny"].update(sajat.get("kedvezmeny", {}))
    ismeretlen = [kulcs for kulcs in sajat if kulcs not in ALAP]
    ismeretlen += [f"kedvezmeny.{kulcs}" for kulcs in kesz["kedvezmeny"] if kulcs not in ALAP["kedvezmeny"]]
    return kesz, sorted(ismeretlen)


def osszeg(munka, beallitas):
    """Egy munka végösszege forintban."""
    kesz = beallitas["oradij"] * munka["perc"] // 60
    for alkatresz in munka.get("alkatreszek") or []:
        kesz += alkatresz["ar"]
    if kesz >= beallitas["kedvezmeny"]["hatar"]:
        kesz = kesz * (100 - beallitas["kedvezmeny"]["szazalek"]) // 100
    return kesz


def jo_perc(perc):
    return isinstance(perc, int) and not isinstance(perc, bool) and perc > 0


open("szamlak.csv", "w").close()
beallitas, ismeretlen = beallitasok("szerviz.toml")
for ut in ismeretlen:
    print("Ismeretlen beállítás:", ut)

try:
    with open("munkak.json", encoding="utf-8") as f:
        munkak = json.load(f)
except json.JSONDecodeError as hiba:
    raise SystemExit(f"munkak.json, {hiba.lineno}. sor: {hiba.msg}")

szamlak = []
for i, munka in enumerate(munkak):
    if jo_perc(munka.get("perc")):
        szamlak.append((munka["vevo"], osszeg(munka, beallitas)))
    else:
        print(f"Hibás munka: munkak[{i}].perc")

with open("szamlak.csv", "w", encoding="utf-8", newline="") as f:
    iro = csv.writer(f, delimiter=";")
    iro.writerow(["vevo", "osszeg"])
    for szamla in szamlak:
        iro.writerow(szamla)
print(f"{len(szamlak)} számla, {sum([ar for vevo, ar in szamlak])} Ft")
