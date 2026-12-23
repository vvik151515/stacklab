folder.write("nevjegy.py", '''\
from datetime import date


def nevjegy(sor):
    """Egy táblázatsorból az új névjegy; hibás sornál ValueError."""
    if None in sor or None in sor.values():
        raise ValueError("nem négy mező")
    if not sor["nev"].strip():
        raise ValueError("nincs név")
    telefon = sor["telefon"].replace(" ", "").replace("-", "")
    if not telefon.removeprefix("+").isdecimal():
        raise ValueError(f"rossz telefonszám: {sor['telefon']}")
    csoportok = [resz.strip() for resz in sor["csoportok"].split(",") if resz.strip()]
    szuletett = None
    if sor["szuletett"].strip():
        szuletett = date.fromisoformat(sor["szuletett"].strip()).isoformat()
    return {"nev": sor["nev"].strip(), "telefon": telefon, "csoportok": csoportok, "szuletett": szuletett}
''')

folder.write("koltoztet.py", '''\
import csv
import json
from pathlib import Path

from nevjegy import nevjegy

kesz = []
kimaradt = 0
try:
    with open("nevjegyek.csv", encoding="utf-8-sig", newline="") as f:
        for szam, sor in enumerate(csv.DictReader(f, delimiter=";"), start=2):
            try:
                kesz.append(nevjegy(sor))
            except ValueError:
                print(f"Kimaradt, {szam}. sor: {sor['nev'].strip() or '?'}")
                kimaradt += 1
                raise SystemExit(1)
except FileNotFoundError:
    raise SystemExit("Nincs meg a nevjegyek.csv.")

uj = Path("nevjegyek.uj")
with open(uj, "w", encoding="utf-8") as f:
    json.dump(kesz, f, ensure_ascii=False, indent=2)
uj.replace("nevjegyek.json")
print(f"{len(kesz)} névjegy kész, {kimaradt} kimaradt")
if kimaradt:
    raise SystemExit(1)
''')

folder.write("teszt_nevjegy.py", '''\
from nevjegy import nevjegy


def szol(sor):
    try:
        nevjegy(sor)
    except ValueError:
        return True
    return False


jo = {"nev": "Kiss Anna", "telefon": "06 30 123-4567", "csoportok": "család, úszás", "szuletett": "1990-05-04"}
kesz = nevjegy(jo)
assert kesz["telefon"] == "06301234567"
assert kesz["csoportok"] == ["család", "úszás"]
ures = dict(jo)
ures.update({"csoportok": "", "szuletett": ""})
assert nevjegy(ures)["csoportok"] == [] and nevjegy(ures)["szuletett"] is None
rossz = dict(jo)
rossz["szuletett"] = "1990-02-30"
assert szol(rossz)
rossz = dict(jo)
rossz["telefon"] = "hívd fel"
assert szol(rossz)
''')
