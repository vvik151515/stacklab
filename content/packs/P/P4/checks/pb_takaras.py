"""P4 pb-takaras: számjegyek helyén csillag."""

# ruff: noqa: F821 - the check runner provides run_with


def _expect(szoveg, want):
    _, out = run_with({"szoveg": szoveg})
    assert out.strip() == want, f"{szoveg!r}: {want!r} kellene, ez jött: {out.strip()!r}"


def check_sample(solution, stdout):
    """HU42-1177"""
    _expect("HU42-1177", "HU**-****")


def check_other(solution, stdout):
    """számjegy nélküli és csupa számjegy szöveg"""
    _expect("nincs benne", "nincs benne")
    _expect("30 1234567", "** *******")
