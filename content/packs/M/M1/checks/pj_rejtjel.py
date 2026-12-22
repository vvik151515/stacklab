"""M1 pj-rejtjel: eltolásos titkosírás megfejtése ismert szavak alapján, csak a kiírtak alapján."""

LETTERS = [
    "Kedves Anna! A nyaralás remek, minden nap a tóban fürdünk.",
    "Holnap délután a vonattal érkezem, várj az állomáson.",
    "Kedves Péter, a kert most a legszebb, a rózsa is nyílik.",
]


def _shift(text, by):
    out = ""
    for c in text:
        if "a" <= c <= "z":
            c = chr((ord(c) - 97 + by) % 26 + 97)
        elif "A" <= c <= "Z":
            c = chr((ord(c) - 65 + by) % 26 + 65)
        out += c
    return out


STDIN = "".join(f"{x}\n" for x in LETTERS) + "\n" + _shift("Kedves Anna! Holnap érkezem a vonattal.", 3) + "\n\n"


def _run(letters, cards):
    text = "".join(f"{x}\n" for x in (*letters, "", *cards, ""))
    try:
        return run_program(text)  # noqa: F821 - the check runner provides it
    except AssertionError:
        raise
    except Exception as exc:
        raise AssertionError(f"a {cards} lapoknál leáll: {type(exc).__name__}: {exc}") from None


def _after(out, start):
    return [line[line.index(start) :].strip() for line in out.split("\n") if start in line]


def _expect(out, start, want, told):
    got = _after(out, start)
    assert got == [f"{start} {w}" for w in want], f"{told} után ez kellene: {[f'{start} {w}' for w in want]}, de ez lett: {got}"


def check_example(solution, stdout):
    """3-as eltolású lap"""
    _expect(stdout, "Eltolás:", ["3"], "a mintalap")
    _expect(stdout, "Üzenet:", ["Kedves Anna! Holnap érkezem a vonattal."], "a mintalap")
    _expect(stdout, "Megfejtve:", ["1/1"], "a mintalap")


def check_every_shift(solution, stdout):
    """minden eltolás, a 0 és a 25 is"""
    plain = "Kedves Zoe, a rózsa nyílik, minden szép! Xaver 1912."
    shifts = (0, 1, 13, 25)
    cards = [_shift(plain, k) for k in shifts]
    out = _run(LETTERS, cards)
    _expect(out, "Eltolás:", [str(k) for k in shifts], f"a {shifts} eltolású lapok")
    _expect(out, "Üzenet:", [plain] * 4, f"a {shifts} eltolású lapok")
    _expect(out, "Megfejtve:", ["4/4"], f"a {shifts} eltolású lapok")


def check_unknown(solution, stdout):
    """három ismert szó alatt: ismeretlen"""
    two = _shift("Kedves Anna! Megjött csomagod.", 5)
    out = _run(LETTERS, [two, _shift("Kedves Anna! Holnap jövök.", 5)])
    _expect(out, "Eltolás:", ["ismeretlen", "5"], "egy két és egy három ismert szót tartalmazó lap")
    _expect(out, "Üzenet:", ["Kedves Anna! Holnap jövök."], "egy két és egy három ismert szót tartalmazó lap")
    _expect(out, "Megfejtve:", ["1/2"], "egy két és egy három ismert szót tartalmazó lap")


def check_different_words(solution, stdout):
    """a többször leírt szó egynek számít"""
    out = _run(LETTERS, [_shift("Kedves, kedves, kedves Anna! Anna!", 9)])
    _expect(out, "Eltolás:", ["ismeretlen"], "'Kedves, kedves, kedves Anna! Anna!' rejtjelezve")


def check_marks(solution, stdout):
    """a szóhoz tapadó írásjel és a nagybetű nem számít"""
    out = _run(["VONAT, kert? rózsa!"], [_shift("Vonat. KERT, Rózsa?", 21)])
    _expect(out, "Eltolás:", ["21"], "'Vonat. KERT, Rózsa?' rejtjelezve")


def check_best(solution, stdout):
    """több elfogadható eltolásnál a legtöbb ismert szó nyer"""
    # az 1-gyel visszatolt lap négy, a 0-val visszatolt három ismert szót ad
    letters = ["alma barack citrom dinnye", "bmnb cbsbdl djuspn"]
    out = _run(letters, [_shift("alma barack citrom dinnye", 1)])
    _expect(out, "Eltolás:", ["1"], "egy két eltolással is elfogadható lap")


def check_empty(solution, stdout):
    """lap nélkül is rendben véget ér"""
    _expect(_run(LETTERS, []), "Megfejtve:", ["0/0"], "nulla rejtjeles lap")
