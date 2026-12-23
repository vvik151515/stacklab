"""P4 gy-nyomtato: pont a végén, üres sorok, túl széles sorok."""

# ruff: noqa: F821 - the check runner provides run_program
STDIN = "Jegy\n\nBudapest - Pécs\n.\n"


def _expect(lines, *want):
    out = run_program("".join(f"{x}\n" for x in lines) + ".\n")
    got = [x for x in out.replace("> ", "").splitlines() if x.strip()]
    assert got == list(want), f"ezekre a sorokra: {lines} (utána pont) ez kellene: {list(want)}; ez jött: {got}"


def check_blank_lines(solution, stdout):
    """az üres sor is sor, a pont a vége"""
    _expect(["Jegy", "", "Budapest - Pécs"], "3 sor, ebből 0 túl széles")


def check_wide(solution, stdout):
    """a túl széles sorok, a megfelelő sorszámmal"""
    _expect(
        ["a" * 37, "", "b" * 10, "c" * 40],
        "1. sor: 5 karakter lelóg",
        "4. sor: 8 karakter lelóg",
        "4 sor, ebből 2 túl széles",
    )


def check_limit(solution, stdout):
    """a pontosan 32 karakteres még elfér, a 33 már nem"""
    _expect(["a" * 32], "1 sor, ebből 0 túl széles")
    _expect(["a" * 33], "1. sor: 1 karakter lelóg", "1 sor, ebből 1 túl széles")


def check_nothing(solution, stdout):
    """rögtön pont"""
    _expect([], "0 sor, ebből 0 túl széles")


def check_dots(solution, stdout):
    """csak az egyetlen pontból álló sor a vége"""
    _expect(["...", "vége."], "2 sor, ebből 0 túl széles")
