"""P8 pb-raktar: bármilyen raktárra jó, a régi fájlra változatlan kimenettel."""

# ruff: noqa: F821 - the check runner provides with_files


def _case(text, want):
    got = [line.strip() for line in with_files({"keszlet.txt": text})[0].splitlines() if line.strip()]
    assert got == want, f"{text!r}: {want} kellene, ez jött: {got}"


def check_same_as_before(solution, stdout):
    """a mai fájlra ugyanaz"""
    _case("Pécs;15\nGyőr;40\nGyőr;5\n", ["Győr: 45", "Pécs: 15", "Összesen: 60"])


def check_new_place(solution, stdout):
    """megnyílik a szegedi raktár"""
    _case("Szeged;7\nPécs;15\nGyőr;40\nSzeged;3\n", ["Győr: 40", "Pécs: 15", "Szeged: 10", "Összesen: 65"])


def check_any_place(solution, stdout):
    """később egészen más raktárak"""
    _case("Vác;2\nBaja;9\nMakó;4\nBaja;1\n", ["Baja: 10", "Makó: 4", "Vác: 2", "Összesen: 16"])
