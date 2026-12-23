"""P9 pb-arfolyam: a régi fájl csak teljes, hibátlan új adat után cserélődik."""

# ruff: noqa: F821 - the check runner provides with_files
OLD = "EUR: 398\nUSD: 361\n"
KEPT = "A tegnapi árfolyam maradt."


def _case(new, want, said):
    given = {"arfolyam.txt": OLD} | ({} if new is None else {"uj.txt": new})
    out, after = with_files(given)
    got = after.get("arfolyam.txt", "").replace("\r\n", "\n")
    what = "hiányzó uj.txt" if new is None else f"uj.txt: {new!r}"
    assert got == want, f"{what}: az arfolyam.txt tartalma {want!r} kellene, ez lett: {got!r}"
    assert out.strip() == said, f"{what}: a képernyőn {said!r} kellene, ez jött: {out.strip()!r}"


def check_missing(solution, stdout):
    """nincs uj.txt"""
    _case(None, OLD, KEPT)


def check_bad(solution, stdout):
    """egy hibás sor, akár az utolsó is"""
    for new in ("EUR;401\nUSD;?\n", "EUR\nUSD;365\n", "EUR;401\nUSD;365;1\n"):
        _case(new, OLD, KEPT)


def check_new(solution, stdout):
    """teljes új adat"""
    _case("EUR;401\nCHF;420\n", "EUR: 401\nCHF: 420\n", "Frissítve.")
