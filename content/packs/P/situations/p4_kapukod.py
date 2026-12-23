TITLE = "Túl könnyű kapukód"
CHAPTER = "P4"
OBJECTIVES = "P4.o4 P4.o5"

TASK = """
Egy társasházban a lakók maguk választanak $length számjegyű kapukódot. A kezelő azt kéri, hogy két **egymás melletti** számjegy ne legyen egyforma: a `$bad` nem jó, mert kétszer egymás után ugyanaz a jegy áll benne; a `$good` jó, pedig van benne kétszer szereplő jegy.

A program kérjen be egy kódot (biztosan $length számjegy), és írja ki az **első** ilyen pár helyét, például `Egyforma: 3. és 4. számjegy`, vagy ha nincs ilyen, azt, hogy `A kód rendben.`
"""
SOLUTION = """
kod = input("Kód: ").strip()
for i in range(len(kod) - 1):
    if kod[i] == kod[i + 1]:
        print(f"Egyforma: {i + 1}. és {i + 2}. számjegy")
        break
else:
    print("A kód rendben.")
"""
WHY = """
Itt nem elég a karakter, a szomszédja is kell, ezért indexeken megyünk végig. Az utolsó számjegynek nincs jobb oldali szomszédja: a ciklus eggyel hamarabb áll meg, `range(len(kod) - 1)`.

Az első találatnál `break`, így csak egy pár íródik ki. A „rendben” az egész kódról szól, ezért csak a ciklus végén dőlhet el: a ciklus `else` ágában, vagy egy jelzőváltozó után.
"""
MISTAKES = [
    (
        "Az utolsó két számjegyet nem hasonlítottad össze: a `range` záró értéke nincs benne, ezért `len(kod) - 1` elég, `- 2` már sok.",
        """
kod = input().strip()
for i in range(len(kod) - 2):
    if kod[i] == kod[i + 1]:
        print(f"Egyforma: {i + 1}. és {i + 2}. számjegy")
        break
else:
    print("A kód rendben.")
""",
    ),
    (
        "Az első pár után nem álltál meg: a többit is kiírtad, és a végén a „rendben” sor is megjelent.",
        """
kod = input().strip()
for i in range(len(kod) - 1):
    if kod[i] == kod[i + 1]:
        print(f"Egyforma: {i + 1}. és {i + 2}. számjegy")
else:
    print("A kód rendben.")
""",
    ),
    (
        "A helyeket 0-tól számoltad. Az index 0-tól indul, az emberek viszont 1-től számozzák a jegyeket.",
        """
kod = input().strip()
for i in range(len(kod) - 1):
    if kod[i] == kod[i + 1]:
        print(f"Egyforma: {i}. és {i + 1}. számjegy")
        break
else:
    print("A kód rendben.")
""",
    ),
]


def _code(rng, length, pairs=()):
    """Neighbours differ, except at the given places."""
    out = [rng.randint(0, 9)]
    for k in range(1, length):
        same = k - 1 in pairs
        out.append(out[-1] if same else (out[-1] + rng.randint(1, 9)) % 10)
    return "".join(map(str, out))


def make(rng):
    length = rng.randint(5, 8)
    a, b, c = rng.sample(range(10), 3)
    return {
        "length": length,
        "bad": _code(rng, length, (rng.randint(0, length - 2),)),
        "good": (f"{a}{b}{a}{c}" * 2)[:length],
    }


def cases(rng, v):
    n = v["length"]
    places = [(2,), (), (n - 2,), (0,), (1, n - 2), (0, 1)]
    return [{"stdin": _code(rng, n, p)} for p in places]
