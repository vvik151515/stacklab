"""P4 pb-teendok: minden harmadik és minden ötödik nap, egybeeséssel."""

# ruff: noqa: F821 - the check runner provides run_with


def _expect(napok, *want):
    _, out = run_with({"napok": napok})
    got = [line.strip() for line in out.splitlines() if line.strip()]
    for line in want:
        assert line in got, f"{napok} napra ez a sor hiányzik: {line!r}; ez jött: {got}"
    assert got == list(want), f"{napok} napra ezek a sorok kellenek: {list(want)}; ez jött: {got}"


def check_short(solution, stdout):
    """6 nap: frissítés és naplótörlés külön napokon, az utolsó nap is kell"""
    _expect(6, "3. nap: frissítés", "5. nap: naplótörlés", "6. nap: frissítés")


def check_both(solution, stdout):
    """15 nap: a 15. napon mindkettő, egy sorban"""
    _expect(
        15,
        "3. nap: frissítés",
        "5. nap: naplótörlés",
        "6. nap: frissítés",
        "9. nap: frissítés",
        "10. nap: naplótörlés",
        "12. nap: frissítés",
        "15. nap: frissítés, naplótörlés",
    )


def check_nothing(solution, stdout):
    """2 nap: nincs teendő, nincs kiírás"""
    _expect(2)
