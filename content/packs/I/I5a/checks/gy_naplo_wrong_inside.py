SOROK = [
    "TypeError: can only concatenate str (not \"int\") to str",
    "  NameError: name 'ar' is not defined",
    "File \"bolt.py\", line 3: see above",
    "NameError: name 'osszeg' is not defined",
    "KeyError",
]


def osszegez(sorok):
    darab = {}
    for sor in sorok:
        fajta, jel, _ = sor.strip().partition(":")
        if jel and "Error" in fajta:
            darab[fajta] = darab.get(fajta, 0) + 1
    return sorted(darab.items(), key=lambda par: (-par[1], par[0]))


print(osszegez(SOROK))
