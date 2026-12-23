"""P9 pb-szint: a hibás sor kimarad, a többi számít."""

# ruff: noqa: F821 - the check runner provides with_files


def _case(files, want):
    out, _ = with_files(files)
    got = [line.strip() for line in out.splitlines() if line.strip()]
    assert got == want, f"{files}: {want} kellene, ez jött: {got}"


def check_given(solution, stdout):
    """a mellékelt leltár"""
    _case({"leltar.txt": "anya;40\ncsavar;?\nalátét;15\n"}, ["Kihagyva: csavar;?", "Összesen: 55"])


def check_other_rows(solution, stdout):
    """több rossz sor, a végén is"""
    _case({"leltar.txt": "a;1;2\nb;7\nc\nd;3\ne;\n"}, ["Kihagyva: a;1;2", "Kihagyva: c", "Kihagyva: e;", "Összesen: 10"])
    _case({"leltar.txt": "a;1\nb;2\n"}, ["Összesen: 3"])


def check_missing(solution, stdout):
    """hiányzó fájl"""
    _case({}, ["Nincs leltar.txt."])
