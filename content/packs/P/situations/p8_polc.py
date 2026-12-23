TITLE = "Mi van a polcon?"
CHAPTER = "P8"
OBJECTIVES = "P8.o1 P8.o3"
KIND = "read"

TASK = """
Egy polc tartalmát vezeti a program a `polc.txt` fájlban. Olvasd végig, és közben rajzold le a fájlt minden blokk után. Írd le pontosan, mit ír ki a képernyőre, sortörésekkel együtt.
"""
SOLUTION = r"""
with open("polc.txt", "w", encoding="utf-8") as f:
    f.write("$a\n")
    f.write("$b")
    f.write("$c\n")

with open("polc.txt", "a", encoding="utf-8") as f:
    f.write("$d\n")

with open("polc.txt", encoding="utf-8") as f:
    print("1:", f.readline().rstrip("\n"))
    darab = 0
    for sor in f:
        darab += 1
        print("2:", sor.rstrip("\n"))
    print("3:", darab, repr(f.read()))

with open("polc.txt", "w", encoding="utf-8") as f:
    f.write("$e\n")

with open("polc.txt", encoding="utf-8") as f:
    print("4:", repr(f.read()))
"""
WHY = """
Három szabály dönt. A `write` nem tesz sorvége jelet, ezért két írás egy sorba is kerülhet. Az olvasási hely csak előre halad: amit a `readline` elvitt, a ciklus már nem látja, és a ciklus után a `read` üres szöveget ad. A `"w"` a megnyitáskor mindent töröl, az `"a"` a végére ír.
"""
MISTAKES = [
    (
        "Minden `write` hívást külön sornak vettél. A második szöveg végén nincs `\\n`, ezért a harmadik ugyanabban a sorban folytatódik.",
        r"""
with open("polc.txt", "w", encoding="utf-8") as f:
    f.write("$a\n")
    f.write("$b\n")
    f.write("$c\n")

with open("polc.txt", "a", encoding="utf-8") as f:
    f.write("$d\n")

with open("polc.txt", encoding="utf-8") as f:
    print("1:", f.readline().rstrip("\n"))
    darab = 0
    for sor in f:
        darab += 1
        print("2:", sor.rstrip("\n"))
    print("3:", darab, repr(f.read()))

with open("polc.txt", "w", encoding="utf-8") as f:
    f.write("$e\n")

with open("polc.txt", encoding="utf-8") as f:
    print("4:", repr(f.read()))
""",
    ),
    (
        "A ciklus nem kezdi elölről a fájlt: az első sort a `readline` már elvitte.",
        r"""
with open("polc.txt", "w", encoding="utf-8") as f:
    f.write("$a\n")
    f.write("$b")
    f.write("$c\n")

with open("polc.txt", "a", encoding="utf-8") as f:
    f.write("$d\n")

with open("polc.txt", encoding="utf-8") as f:
    print("1:", f.readline().rstrip("\n"))
    darab = 0
    for sor in open("polc.txt", encoding="utf-8"):
        darab += 1
        print("2:", sor.rstrip("\n"))
    print("3:", darab, repr(f.read()))

with open("polc.txt", "w", encoding="utf-8") as f:
    f.write("$e\n")

with open("polc.txt", encoding="utf-8") as f:
    print("4:", repr(f.read()))
""",
    ),
    (
        'Az utolsó blokknál megtartottad a korábbi sorokat. A `"w"` már a megnyitáskor kiüríti a fájlt.',
        r"""
with open("polc.txt", "w", encoding="utf-8") as f:
    f.write("$a\n")
    f.write("$b")
    f.write("$c\n")

with open("polc.txt", "a", encoding="utf-8") as f:
    f.write("$d\n")

with open("polc.txt", encoding="utf-8") as f:
    print("1:", f.readline().rstrip("\n"))
    darab = 0
    for sor in f:
        darab += 1
        print("2:", sor.rstrip("\n"))
    print("3:", darab, repr(f.read()))

with open("polc.txt", "a", encoding="utf-8") as f:
    f.write("$e\n")

with open("polc.txt", encoding="utf-8") as f:
    print("4:", repr(f.read()))
""",
    ),
]


def make(rng):
    a, b, c, d, e = rng.sample(["só", "rizs", "tea", "liszt", "méz", "bors", "cukor", "kakaó"], 5)
    return {"a": a, "b": b, "c": c, "d": d, "e": e}


def cases(rng, v):
    return [{}]
