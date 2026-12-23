from datetime import date


def hibak(foglalas):
    talalt = []
    if not (foglalas.get("nev") or "").strip():
        talalt.append("nev: hiányzik")
    letszam = foglalas.get("letszam")
    if not isinstance(letszam, int) or isinstance(letszam, bool) or not 1 <= letszam <= 8:
        talalt.append("letszam: 1 és 8 közötti egész szám kell")
    reszek = (foglalas.get("nap") or "").split("-")
    if len(reszek) != 3 or not all([r.isdecimal() for r in reszek]):
        talalt.append("nap: nem létező nap")
    return talalt


print(hibak({"nev": "Kiss Anna", "letszam": 4, "nap": "2026-05-04"}))
print(hibak({"nev": "  ", "letszam": "4", "nap": "2026-02-30"}))
