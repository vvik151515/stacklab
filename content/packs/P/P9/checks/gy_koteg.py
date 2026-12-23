"""P9 gy-koteg: rangsor csak hibátlan listából."""

# ruff: noqa: F821 - the check runner provides ends_with
OLD = "Medvék: 38\nRókák: 30\n"


def _run(text):
    given = {"rangsor.txt": OLD} | ({} if text is None else {"pontok.txt": text})
    out, after, left = ends_with(given)
    lines = [line.strip() for line in out.splitlines() if line.strip()]
    return lines, left.strip(), after.get("rangsor.txt", "").replace("\r\n", "\n")


def _stops(text, rows, want):
    got, left, table = _run(text)
    assert table == OLD, f"{text!r}: a régi rangsornak meg kellett volna maradnia, most ez van benne: {table!r}"
    assert left == want, f"{text!r}: {want!r} üzenettel kell leállnia; ez jött: {left or got!r}"
    assert got == rows, f"{text!r}: a képernyőn {rows} kellene, ez jött: {got}"


def check_bad_rows(solution, stdout):
    """minden hibás sor látszik, a rangsor marad"""
    rows = ["3. sor hibás: Zsiráfok;sok", "6. sor hibás: Hódok;77"]
    text = "Baglyok;41\nRókák;23\nZsiráfok;sok\nMedvék;32\n\nHódok;77\n"
    _stops(text, rows, "2 hibás sor, a rangsor nem változott.")
    _stops("A;50\nB;51\n", ["2. sor hibás: B;51"], "1 hibás sor, a rangsor nem változott.")
    _stops("A\n", ["1. sor hibás: A"], "1 hibás sor, a rangsor nem változott.")


def check_good(solution, stdout):
    """hibátlan listából új rangsor"""
    got, left, table = _run("Rókák;23\nBaglyok;41\n\nMedvék;23\nHódok;50\nCinkék;0\n")
    assert not left, f"hibátlan listánál nem állhatna le, mégis ezzel ért véget: {left!r}"
    want = "Hódok: 50\nBaglyok: 41\nMedvék: 23\nRókák: 23\nCinkék: 0\n"
    assert table == want, f"a rangsor.txt tartalma {want!r} kellene, ez lett: {table!r}"
    assert got == ["Kész: 5 csapat"], f"['Kész: 5 csapat'] kellene, ez jött: {got}"


def check_nothing(solution, stdout):
    """hiányzó és üres bemenet"""
    _stops(None, [], "Nincs pontok.txt.")
    _stops("\n", [], "Nincs érvényes eredmény.")
