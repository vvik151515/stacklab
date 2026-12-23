TITLE = "Mit nyomtat a címkenyomtató?"
CHAPTER = "P1"
OBJECTIVES = "P1.o1 P1.o2"
KIND = "read"

TASK = """
Egy raktár programja címkét nyomtat a dobozokra. A programban szövegek és számok keverednek. Olvasd végig soronként, és írd le pontosan, mit ír ki, sortörésekkel együtt.
"""
SOLUTION = """
print("=" * $width)
print("Polc:", "$shelf" + "$row")
print("Darab:", $shelf + $row)
print("Doboz:", $items // $box, "teli, kimarad", $items % $box)
print("Átlag:", $total / $parts)
print("$shelf + $row")
"""
WHY = """
Minden sornál két kérdés dönt: idézőjelben áll-e, amit látsz, és melyik művelet van a két érték között.

- Két szöveg között a `+` egymás után illeszt, két szám között összead. Ezért más a „Polc” és a „Darab” sora, pedig ugyanazok a számjegyek szerepelnek bennük.
- A `//` és a `%` egész számot ad, a `/` mindig tört számot, akkor is, ha maradék nélkül megy.
- Az utolsó sor egyetlen szöveg. A benne lévő műveletet a Python nem számolja ki.
"""
MISTAKES = [
    (
        "A „Polc” sorában összeadtad a két számot. Idézőjelben állnak, tehát szövegek, és a `+` egymás után illeszti őket.",
        """
print("=" * $width)
print("Polc:", $shelf + $row)
print("Darab:", $shelf + $row)
print("Doboz:", $items // $box, "teli, kimarad", $items % $box)
print("Átlag:", $total / $parts)
print("$shelf + $row")
""",
    ),
    (
        "Az „Átlag” sorában egész számot írtál. A `/` eredménye mindig tört szám, ezért ott a tizedespont és utána egy nulla.",
        """
print("=" * $width)
print("Polc:", "$shelf" + "$row")
print("Darab:", $shelf + $row)
print("Doboz:", $items // $box, "teli, kimarad", $items % $box)
print("Átlag:", $total // $parts)
print("$shelf + $row")
""",
    ),
    (
        "Az utolsó sornál kiszámoltad az összeget. Ami idézőjelben áll, azt a program betű szerint írja ki.",
        """
print("=" * $width)
print("Polc:", "$shelf" + "$row")
print("Darab:", $shelf + $row)
print("Doboz:", $items // $box, "teli, kimarad", $items % $box)
print("Átlag:", $total / $parts)
print($shelf + $row)
""",
    ),
]


def make(rng):
    box, parts = rng.randint(6, 12), rng.randint(3, 6)
    return {
        "width": rng.randint(6, 12),
        "shelf": rng.randint(11, 48),
        "row": rng.randint(2, 9),
        "items": box * rng.randint(4, 9) + rng.randint(1, box - 1),
        "box": box,
        "total": parts * rng.randint(12, 40),
        "parts": parts,
    }


def cases(rng, v):
    return [{}]
