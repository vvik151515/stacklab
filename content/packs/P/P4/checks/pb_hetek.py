"""P4 pb-hetek: hány hét alatt jön össze az ár."""

# ruff: noqa: F821 - the check runner provides run_with


def _expect(ar, heti, want):
    _, out = run_with({"ar": ar, "heti": heti})
    assert out.strip() == f"{want} hét", f"{ar} Ft ár és heti {heti} Ft: {want} hét kellene, ez jött: {out.strip()!r}"


def check_sample(solution, stdout):
    """96 000 Ft, heti 15 000: 7 hét"""
    _expect(96000, 15000, 7)


def check_exact(solution, stdout):
    """pontosan kijön: 60 000 Ft, heti 15 000: 4 hét"""
    _expect(60000, 15000, 4)


def check_other(solution, stdout):
    """egyetlen hét is elég lehet"""
    _expect(5000, 8000, 1)
