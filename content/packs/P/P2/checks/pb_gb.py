"""P2 pb-gb: a mértékegység bármilyen betűkkel állhat."""

# ruff: noqa: F821 - the check runner provides run_program
STDIN = "500 GB\n"


def _expect(typed, want):
    try:
        out = run_program(f"{typed}\n")
    except ValueError as exc:
        raise AssertionError(f"{typed!r} bemenetre hibával leáll: {exc}") from None
    assert f"A fele: {want} GB" in out, f"{typed!r} bemenetre A fele: {want} GB kellene, ez jött: {out.strip()!r}"


def check_old(solution, stdout):
    """az eddig jó válaszok továbbra is jók: 500, 500 GB"""
    _expect("500", "250.0")
    _expect(" 80 GB ", "40.0")


def check_letters(solution, stdout):
    """gb, Gb és gB is elfogadott"""
    for typed in ("500 gb", "500Gb", "500 gB "):
        _expect(typed, "250.0")
