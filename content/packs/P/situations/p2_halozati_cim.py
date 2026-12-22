TITLE = "Hálózati kártyák címei egységes alakban"
CHAPTER = "P2"
OBJECTIVES = "P2.o2 P2.o3 P2.o4"

TASK = """
Minden hálózati kártyának van egy 12 hexadecimális jegyből álló címe. A leltárba ezeket különféle alakban írták be: hol nagybetűvel, hol szóközökkel az elején vagy a végén, a párok között pedig kötőjellel.

A program kérjen be egy ilyen címet, és írja ki:

- a címet egységes alakban: szóközök nélkül, kisbetűvel, kettősponttal elválasztva;
- az első három párt, ez azonosítja a gyártót;
- az utolsó három párt, ez azonosítja a kártyát.
"""
SOLUTION = """
nyers = input("Cím: ")
cim = nyers.strip().lower().replace("-", ":")
print(f"Cím: {cim}")
print(f"Gyártó: {cim[:8]}")
print(f"Kártya: {cim[9:]}")
"""
WHY = """
Előbb a teljes címet hozd egységes alakra, és csak utána darabold: így a helyek mindig ugyanott vannak. Három pár a két kettősponttal együtt 8 karakter, ezért a gyártó a `[:8]`. A 8-as helyen egy kettőspont áll, a kártya része a 9-es helytől kezdődik.
"""
MISTAKES = [
    (
        "A második rész a kettősponttal kezdődik: a szelet egy hellyel korábban indul a kelleténél.",
        """
cim = input().strip().lower().replace("-", ":")
print(f"Cím: {cim}")
print(f"Gyártó: {cim[:8]}")
print(f"Kártya: {cim[8:]}")
""",
    ),
    (
        "A szóközök levágása kimaradt, ezért a darabolás elcsúszik.",
        """
cim = input().lower().replace("-", ":")
print(f"Cím: {cim}")
print(f"Gyártó: {cim[:8]}")
print(f"Kártya: {cim[9:]}")
""",
    ),
    (
        "A metódus új szöveget ad vissza, a régit nem változtatja meg: az eredményt el kell tárolni.",
        """
cim = input().strip()
cim.lower()
cim = cim.replace("-", ":")
print(f"Cím: {cim}")
print(f"Gyártó: {cim[:8]}")
print(f"Kártya: {cim[9:]}")
""",
    ),
]


def make(rng):
    return {}


def cases(rng, v):
    def address(before, after):
        pairs = [f"{rng.randrange(256):02X}" for _ in range(5)] + [rng.choice(["AF", "BC", "D4", "E9"])]
        return {"stdin": before + "-".join(pairs) + after}

    return [address("", ""), address("  ", " "), address(" ", ""), address("", "   "), address("", "")]
