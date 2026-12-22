TITLE = "Az áramdíj-számoló, amely elromlott"
CHAPTER = "P1"
KIND = "debug"
OBJECTIVES = "P1.o3 P1.o4 P1.o5"

TASK = """
Egy kolléga programja azt számolná ki, mennyibe kerül egy folyamatosan működő gép egy havi áramfogyasztása. Most hibaüzenettel leáll, és a hibaüzenet kijavítása után sem ad jó eredményt.

- A gép **$watt watt** teljesítményt vesz fel, éjjel-nappal, 30 napon át.
- 1 kilowattóra 1000 wattóra, és **$price Ft**-ba kerül.

Javítsd ki a programot. A kiírt szövegek maradjanak, és a program más géppel is működjön. Ellenőrizd kézzel az eredményt.
"""
STARTER = """
watt = $watt
ar = $price

fogyasztas = watt * 24 * 30 / 100
koltseg = Fogyasztas * ar
print("Fogyasztás (kWh):", round(fogyasztas, 1))
print("Költség (Ft):", round(koltseg))
"""
SOLUTION = """
watt = $watt
ar = $price

fogyasztas = watt * 24 * 30 / 1000
koltseg = fogyasztas * ar
print("Fogyasztás (kWh):", round(fogyasztas, 1))
print("Költség (Ft):", round(koltseg))
"""
WHY = """
A `NameError` azt jelzi, hogy a program egy soha létre nem hozott nevet használ: a `Fogyasztas` és a `fogyasztas` a Pythonnak két külön név. Ezt a hibát a gép megtalálja helyetted.

A másikat nem: a wattórát 1000-rel kell osztani, hogy kilowattóra legyen, a program viszont 100-zal osztott. Az ilyen hiba csak akkor derül ki, ha az eredményt kézzel vagy becsléssel ellenőrzöd.
"""
MISTAKES = [
    (
        "A hibaüzenet eltűnt, de a mértékegység-átváltás még rossz: 1 kWh 1000 Wh.",
        """
watt = $watt
ar = $price
fogyasztas = watt * 24 * 30 / 100
koltseg = fogyasztas * ar
print("Fogyasztás (kWh):", round(fogyasztas, 1))
print("Költség (Ft):", round(koltseg))
""",
    ),
    (
        "Ez egyetlen nap fogyasztása, nem 30 napé.",
        """
watt = $watt
ar = $price
fogyasztas = watt * 24 / 1000
koltseg = fogyasztas * ar
print("Fogyasztás (kWh):", round(fogyasztas, 1))
print("Költség (Ft):", round(koltseg))
""",
    ),
]


def make(rng):
    return {"watt": rng.randrange(150, 801, 25), "price": rng.randint(36, 95)}


def cases(rng, v):
    return [{}] + [
        {"values": {"watt": rng.randrange(60, 1201, 5), "ar": rng.randint(30, 120)}} for _ in range(4)
    ]
