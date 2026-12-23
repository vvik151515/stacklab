rendeles = {
    "vevo": {"nev": "Kiss Anna", "varos": "Pécs"},
    "tetelek": [
        {"aru": "lámpa", "db": 2, "ar": 7900},
        {"aru": "izzó", "db": 4, "ar": 1200},
    ],
}
print("Város:", rendeles["vevo"]["varos"])
print("Első tétel:", rendeles["tetelek"][0]["aru"])
print("Végösszeg:", sum(t["ar"] for t in rendeles["tetelek"]))
