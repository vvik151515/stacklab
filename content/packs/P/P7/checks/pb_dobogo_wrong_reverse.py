arak = {"villa": 900, "serpenyő": 7200, "tál": 2400, "lábas": 7200, "kés": 3100}
sorrend = sorted(arak.items(), key=lambda par: (par[1], par[0]), reverse=True)
for nev, ar in sorrend[:3]:
    print(nev)
