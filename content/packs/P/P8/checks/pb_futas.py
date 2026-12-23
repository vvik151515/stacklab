"""P8 pb-futas: üres és hibás sorok, sorszámmal."""

# ruff: noqa: F821 - the check runner provides with_files


def _lines(text):
    return [line.strip() for line in with_files({"futas.txt": text})[0].splitlines() if line.strip()]


def check_shown(solution, stdout):
    """a mellékelt napló"""
    want = ["3. sor hibás: szerda", "4. sor hibás: péntek;tíz", "Összesen: 20 km"]
    got = [line.strip() for line in stdout.splitlines() if line.strip()]
    assert got == want, f"{want} kellene, ez jött: {got}"


def check_other(solution, stdout):
    """több üres sor, túl sok mező, üres szám"""
    got = _lines("\n\nh;1\nk;2;3\n\nsz;\ncs;40\n")
    want = ["4. sor hibás: k;2;3", "6. sor hibás: sz;", "Összesen: 41 km"]
    assert got == want, f"{want} kellene, ez jött: {got}"


def check_clean(solution, stdout):
    """hibátlan naplónál csak az összeg"""
    got = _lines("h;5\nk;6\n")
    assert got == ["Összesen: 11 km"], f"hibátlan naplónál ez jött: {got}"
