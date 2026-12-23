TITLE = "Ugyanaz a jelszó, mégsem nyit"
CHAPTER = "F3"
OBJECTIVES = "F3.o4"

TASK = """
Egy szabadulószoba ajtaja a beírt jelmondatra nyílik. A csapat betűről betűre azt írta be, ami a papíron áll, az ajtó mégsem nyílt ki. A játékmester kap a géptől két szöveget, és tudni akarja, **hol** az első eltérés.

Írj egy `elteres(egyik, masik)` függvényt. Ha a két szöveg minden kódpontja azonos, az eredmény `None`. Különben egy háromelemű tuple: az első eltérő karakter helye nullától számolva, majd a két ott álló karakter kódpontja `"U+0151"` alakban. Ha az egyik szöveg ott már véget ért, a kódja helyén `"vége"` álljon.

A program végén írd ki az eredményt erre a két szövegre; a nem ASCII-karaktereket itt a kódjukkal írtuk: `$egyik` és `$masik`
"""
SOLUTION = """
def kod(szoveg, hely):
    if hely >= len(szoveg):
        return "vége"
    return f"U+{ord(szoveg[hely]):04X}"


def elteres(egyik, masik):
    for hely in range(max(len(egyik), len(masik))):
        bal = kod(egyik, hely)
        jobb = kod(masik, hely)
        if bal != jobb:
            return hely, bal, jobb
    return None


print(elteres($egyik, $masik))
"""
WHY = """
Itt nem egyformává tenni kell a két szöveget, hanem megmutatni a különbséget. Ezért normalizálni most hiba volna: éppen azt tüntetné el, amit keresünk.

A hosszabb szöveg végéig kell menni. A láthatatlan karakter gyakran a legvégén ül, ahol a rövidebb szöveg már elfogyott. Aki a rövidebbnél megáll, azt mondja, hogy nincs eltérés, és az ajtó továbbra sem nyílik.
"""
MISTAKES = [
    (
        "A rövidebb szöveg végén megálltál. Ha a különbség egy plusz karakter a végén, azt így nem veszed észre.",
        """
def elteres(egyik, masik):
    for hely, (a, b) in enumerate(zip(egyik, masik)):
        if a != b:
            return hely, f"U+{ord(a):04X}", f"U+{ord(b):04X}"
    return None


print(elteres($egyik, $masik))
""",
    ),
    (
        "Összehasonlítás előtt egységes alakra hoztad a szövegeket, és ezzel eltűnt az eltérés, amelyet meg kellene mutatni.",
        """
import unicodedata


def kod(szoveg, hely):
    if hely >= len(szoveg):
        return "vége"
    return f"U+{ord(szoveg[hely]):04X}"


def elteres(egyik, masik):
    egyik = unicodedata.normalize("NFC", egyik)
    masik = unicodedata.normalize("NFC", masik)
    for hely in range(max(len(egyik), len(masik))):
        if kod(egyik, hely) != kod(masik, hely):
            return hely, kod(egyik, hely), kod(masik, hely)
    return None


print(elteres($egyik, $masik))
""",
    ),
    (
        "A helyet egytől számoltad, a feladat nullától kéri.",
        """
def kod(szoveg, hely):
    if hely >= len(szoveg):
        return "vége"
    return f"U+{ord(szoveg[hely]):04X}"


def elteres(egyik, masik):
    for hely in range(max(len(egyik), len(masik))):
        if kod(egyik, hely) != kod(masik, hely):
            return hely + 1, kod(egyik, hely), kod(masik, hely)
    return None


print(elteres($egyik, $masik))
""",
    ),
]

PHRASES = ["bagoly", "nyitott szem", "arany kulcs", "utolsó lámpa", "ötödik óra", "csendes éj"]


def _twin(rng, phrase):
    """The same picture on the screen, other code points."""
    kind = rng.choice(["tail", "space", "inside"])
    if kind == "space" and " " in phrase:
        return phrase.replace(" ", "\u00a0", 1)
    if kind == "inside":
        at = rng.randint(1, len(phrase) - 1)
        return phrase[:at] + rng.choice("\u200b\u00ad") + phrase[at:]
    return phrase + "\u200b"


def make(rng):
    phrase = rng.choice(PHRASES)
    return {"egyik": ascii(phrase), "masik": ascii(_twin(rng, phrase))}


def cases(rng, v):
    phrase = rng.choice(PHRASES)
    pairs = [(phrase, phrase), (phrase, phrase + "\u200b"), (phrase + "\u200b", phrase), ("óra", "o\u0301ra")]
    pairs += [("", ""), ("a b", "a\u00a0b"), ("", "x"), (phrase, _twin(rng, phrase))]
    first = {"call": f"elteres({v['egyik']}, {v['masik']})"}
    return [first] + [{"call": f"elteres({a!a}, {b!a})"} for a, b in pairs]
