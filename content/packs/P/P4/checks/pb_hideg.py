"""P4 pb-hideg: a legkisebb szám, jó kezdőértékkel."""

# ruff: noqa: F821 - the check runner provides run_program
STDIN = "3\n-7\n5\n\n"


def _expect(values, want):
    out = run_program("".join(f"{x}\n" for x in values) + "\n")
    assert out.strip().endswith(f"Leghidegebb: {want} fok"), (
        f"a {values} számokra Leghidegebb: {want} fok kellene, ez jött: {out.strip()!r}"
    )


def check_sample(solution, stdout):
    """3, -7, 5: a legkisebb -7"""
    _expect([3, -7, 5], -7)


def check_warm(solution, stdout):
    """mind fagypont fölött: 5, 3, 8"""
    _expect([5, 3, 8], 3)


def check_cold(solution, stdout):
    """mind fagypont alatt, és egyetlen szám"""
    _expect([-2, -9, -4], -9)
    _expect([12], 12)
