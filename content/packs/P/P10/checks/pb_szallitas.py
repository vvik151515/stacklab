"""P10 pb-szallitas: a két szám a beállításfájlból jön."""

# ruff: noqa: F821 - the check runner provides with_files


def _case(hatar, dij, want):
    text = f'nev = "Teázó"\n\n[szallitas]\ningyenes_felett = {hatar}\ndij = {dij}\n'
    got = [line.strip() for line in with_files({"bolt.toml": text})[0].splitlines() if line.strip()]
    lines = [f"{ertek} Ft + {d} Ft szállítás" for ertek, d in zip((12000, 15000, 31500), want)]
    assert got == lines, f"ingyenes_felett = {hatar}, dij = {dij}: {lines} kellene, ez jött: {got}"


def check_given(solution, stdout):
    """a mellékelt beállítás"""
    _case(20000, 1790, (1790, 1790, 0))


def check_other(solution, stdout):
    """más határ és más díj"""
    _case(12000, 500, (0, 0, 0))
    _case(12001, 990, (990, 0, 0))
    _case(99999, 0, (0, 0, 0))
