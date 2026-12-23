TITLE = "Meteorológiai állomások"
CHAPTER = "P10"
OBJECTIVES = "P10.o3 P7.o3"

TASK = """
Egy szolgáltatás a `meres.json` fájlban küldi az állomások adatait:

```text
{"allomasok": [
  {"nev": "$nev", "helyszin": {"megye": "$megye"}, "meresek": [{"ora": 6, "fok": $a}, {"ora": 12, "fok": $b}]},
  …
]}
```

Írd ki állomásonként a legmagasabb hőmérsékletet és azt, mikor mérték: `$nev ($megye): $max fok, 12 óra`. Egyenlőségnél a korábbi mérés számít. Vannak rosszul küldő állomások:

- a `meresek` hiányozhat, lehet `null` vagy üres lista; ilyenkor `$nev ($megye): nincs mérés`;
- a `helyszin` hiányozhat; ilyenkor a megye helyén `?` álljon.
"""
SOLUTION = """
import json

with open("meres.json", encoding="utf-8") as f:
    adat = json.load(f)

for allomas in adat["allomasok"]:
    megye = allomas.get("helyszin", {}).get("megye", "?")
    meresek = allomas.get("meresek") or []
    if meresek:
        legjobb = max(meresek, key=lambda meres: meres["fok"])
        print(f"{allomas['nev']} ({megye}): {legjobb['fok']} fok, {legjobb['ora']} óra")
    else:
        print(f"{allomas['nev']} ({megye}): nincs mérés")
"""
WHY = """
Állomásonként két út van: a megyéhez `helyszin`, `megye`, a mérésekhez `meresek`, majd a lista minden eleme. Mindkét út első lépésénél fel kell tenni a kérdést: mi van, ha ez a szint nincs meg?

A `get` alapértéke csak a **hiányzó** kulcsra jön. A `null` értéknél a kulcs megvan, és `None` jön vissza, ezért a méréseknél az `or []` kell. Ez az üres listára is ugyanazt adja.

A `max` a `key` függvénnyel a teljes mérést adja vissza, nem csak a fokot, így az óra is kéznél van.
"""
MISTAKES = [
    (
        "A hiányzó mérésre gondoltál, de a `null` értékre nem. Annál a `get` nem az alapértéket, hanem `None` értéket ad, és a `max` megáll.",
        """
import json

with open("meres.json", encoding="utf-8") as f:
    adat = json.load(f)

for allomas in adat["allomasok"]:
    megye = allomas.get("helyszin", {}).get("megye", "?")
    meresek = allomas.get("meresek", [])
    if meresek != []:
        legjobb = max(meresek, key=lambda meres: meres["fok"])
        print(f"{allomas['nev']} ({megye}): {legjobb['fok']} fok, {legjobb['ora']} óra")
    else:
        print(f"{allomas['nev']} ({megye}): nincs mérés")
""",
    ),
    (
        "A legmagasabb hőfokot nullától indítva kerested. Fagyos napon egyik mérés sem nagyobb nullánál.",
        """
import json

with open("meres.json", encoding="utf-8") as f:
    adat = json.load(f)

for allomas in adat["allomasok"]:
    megye = allomas.get("helyszin", {}).get("megye", "?")
    meresek = allomas.get("meresek") or []
    legjobb = {"fok": 0, "ora": 0}
    for meres in meresek:
        if meres["fok"] > legjobb["fok"]:
            legjobb = meres
    if meresek:
        print(f"{allomas['nev']} ({megye}): {legjobb['fok']} fok, {legjobb['ora']} óra")
    else:
        print(f"{allomas['nev']} ({megye}): nincs mérés")
""",
    ),
    (
        "Egyenlőségnél a későbbi mérés maradt meg. A `>=` minden ugyanakkora értéknél cserél.",
        """
import json

with open("meres.json", encoding="utf-8") as f:
    adat = json.load(f)

for allomas in adat["allomasok"]:
    megye = allomas.get("helyszin", {}).get("megye", "?")
    meresek = allomas.get("meresek") or []
    if meresek:
        legjobb = meresek[0]
        for meres in meresek:
            if meres["fok"] >= legjobb["fok"]:
                legjobb = meres
        print(f"{allomas['nev']} ({megye}): {legjobb['fok']} fok, {legjobb['ora']} óra")
    else:
        print(f"{allomas['nev']} ({megye}): nincs mérés")
""",
    ),
    (
        "A hiányzó helyszínnél a program megáll, pedig a mérés ott van.",
        """
import json

with open("meres.json", encoding="utf-8") as f:
    adat = json.load(f)

for allomas in adat["allomasok"]:
    megye = allomas["helyszin"]["megye"]
    meresek = allomas.get("meresek") or []
    if meresek:
        legjobb = max(meresek, key=lambda meres: meres["fok"])
        print(f"{allomas['nev']} ({megye}): {legjobb['fok']} fok, {legjobb['ora']} óra")
    else:
        print(f"{allomas['nev']} ({megye}): nincs mérés")
""",
    ),
]


import json


def _file(*rows):
    return json.dumps({"allomasok": list(rows)}, ensure_ascii=False, indent=1)


def _row(nev, megye, fokok):
    return {
        "nev": nev,
        "helyszin": {"megye": megye},
        "meresek": [{"ora": 6 * k, "fok": fok} for k, fok in enumerate(fokok, 1)],
    }


def make(rng):
    a = rng.randint(-6, 9)
    b = a + rng.randint(3, 12)
    nev, megye = rng.choice([("Kékestető", "Heves"), ("Sopron", "Győr"), ("Zánka", "Veszprém"), ("Mohács", "Baranya")])
    return {"nev": nev, "megye": megye, "a": a, "b": b, "max": b}


def cases(rng, v):
    good = _row(v["nev"], v["megye"], [v["a"], v["b"]])
    cold = _row("Bükk", "Borsod", [-rng.randint(9, 15), -rng.randint(1, 8), -20])
    tie = _row("Siófok", "Somogy", [21, 24, 24, 20])
    no_place = {"nev": "Mobil-1", "meresek": [{"ora": 9, "fok": rng.randint(11, 30)}]}
    silent = [
        {"nev": "Néma-1", "helyszin": {"megye": "Vas"}},
        {"nev": "Néma-2", "helyszin": {"megye": "Zala"}, "meresek": None},
        {"nev": "Néma-3", "meresek": []},
    ]
    return [
        {"files": {"meres.json": text}}
        for text in (
            _file(good),
            _file(good, cold, silent[0]),
            _file(tie, no_place),
            _file(*silent, good),
            _file(cold, tie, good),
        )
    ]
