"""P2 pb-bemenet: két beolvasott szám szorzata."""

STDIN = "12\n50\n"


def _expect(out, want):
    assert f"Összesen: {want} GB" in out, f"'Összesen: {want} GB' kellene, ez jött: {out.strip()!r}"


def check_sample(solution, stdout):
    """12 gép, 50 GB: 600 GB"""
    _expect(stdout, 600)


def check_other(solution, stdout):
    """7 gép, 120 GB: 840 GB"""
    _expect(run_program("7\n120\n"), 840)  # noqa: F821 - the check runner provides it
