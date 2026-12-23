rendeles = {
    "szam": 1042,
    "vevo": {"nev": "Tóth Lili", "cim": {"varos": "Szeged", "utca": "Tisza u. 5."}},
    "tetelek": [
        {"nev": "teáskanna", "db": 1, "ar": 7200},
        {"nev": "bögre", "db": 4, "ar": 1900, "szinek": ["kék", "zöld"]},
    ],
}

varos = rendeles["vevo"]["cim"]["varos"]
masodik_nev = rendeles["tetelek"][0]["nev"]
bogre_elso_szine = rendeles["tetelek"][1]["szinek"][0]
elso_ara = rendeles["tetelek"][0]["db"] * rendeles["tetelek"][0]["ar"]
