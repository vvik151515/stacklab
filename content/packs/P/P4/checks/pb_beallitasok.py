"""P4 pb-beallitasok: a megjegyzéssorok kimaradnak."""

# ruff: noqa: F821 - the check runner provides run_program
STDIN = "port = 8080\nnev = web01\n\n"


def _expect(lines, want):
    out = run_program("".join(f"{x}\n" for x in lines) + "\n")
    assert f"Beállítások: {want}" in out.splitlines()[-1], (
        f"ezekre a sorokra: {lines}, Beállítások: {want} kellene, ez jött: {out.strip()!r}"
    )


def check_old(solution, stdout):
    """megjegyzés nélkül minden sor számít"""
    _expect(["port = 8080", "nev = web01"], 2)
    _expect(["szin = #ff0000"], 1)


def check_comments(solution, stdout):
    """a # jellel kezdődő sor kimarad, akkor is, ha szóköz van előtte"""
    _expect(["# hálózat", "port = 8080", "  # régi", "nev = web01"], 2)
    _expect(["# csak ez"], 0)
