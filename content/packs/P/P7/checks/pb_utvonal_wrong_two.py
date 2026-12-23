rendeles = {
    "vevo": {"nev": "Kiss Anna", "varos": "Pécs"},
    "tetelek": [
        {"aru": "lámpa", "db": 2, "ar": 7900},
        {"aru": "izzó", "db": 4, "ar": 1200},
    ],
}
t = rendeles["tetelek"]
print("Város:", rendeles["vevo"]["varos"])
print("Első tétel:", t[0]["aru"])
print("Végösszeg:", t[0]["db"] * t[0]["ar"] + t[-1]["db"] * t[-1]["ar"])
