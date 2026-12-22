"""F3 gy-utf8: saját UTF-8 kódoló bitműveletekkel."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"

# mind a négy hossz, és a határok két oldala
CHARACTERS = "A~\u007f\u0080őű\u07ff\u0800€\uffff\U00010000😀\U0010ffff"


def _hex(numbers):
    return " ".join(f"{n:02X}" for n in numbers)


def _one(solution, characters):
    for c in characters:
        got = solution.karakter_bajtjai(c)
        assert isinstance(got, list), f"a karakter_bajtjai listát adjon, de {got!r} lett"
        want = list(c.encode("utf-8"))
        assert got == want, f"U+{ord(c):04X} bájtjai: {_hex(want)} kellene, de {_hex(got)} lett"


def check_one(solution, stdout):
    """karakter_bajtjai: egy és két bájt"""
    _one(solution, CHARACTERS[:7])


def check_more(solution, stdout):
    """karakter_bajtjai: három és négy bájt"""
    _one(solution, CHARACTERS[7:])


def check_text(solution, stdout):
    """bajtok: a teljes szöveg egyetlen listában"""
    for text in ("Győr", "", "árvíztűrő 5 €", "a😀b"):
        _eq(solution.bajtok(text), list(text.encode("utf-8")), f"bajtok({text!r})")


def check_count(solution, stdout):
    """karakterek_szama: a kész bájtokból"""
    for text in ("Győr", "", "alma", "5 €", "😀😀"):
        _eq(solution.karakterek_szama(list(text.encode("utf-8"))), len(text), f"karakterek_szama({text!r} bájtjai)")


def check_own_work(solution, stdout):
    """a megoldás bitművelettel készül, nem az encode hívásával"""
    with open(solution.__file__, encoding="utf-8") as f:
        code = "\n".join(line.split("#")[0] for line in f)
    assert ".encode(" not in code, "a feladat most az, hogy encode nélkül oldd meg"
