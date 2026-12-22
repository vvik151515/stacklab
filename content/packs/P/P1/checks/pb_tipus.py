"""P1 pb-tipus: szövegből szám."""


def check_sum(solution, stdout):
    """Összesen: 150 GB"""
    assert stdout.strip() == "Összesen: 150 GB", f"'Összesen: 150 GB' kellene, ez jött: {stdout.strip()!r}"


def check_computed(solution, stdout):
    """az összeget a gép számolja ki"""
    with open(solution.__file__, encoding="utf-8") as f:
        assert "150" not in f.read(), "a 150-et ne írd be, hanem add össze a két méretet"
