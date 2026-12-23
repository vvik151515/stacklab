"""P4 pb-nemall: a megállás ne pontos egyezésre várjon."""

# ruff: noqa: F821 - the check runner provides run_with


def _expect(toltes, want):
    _, out = run_with({"toltes": toltes})
    assert out.strip() == f"{want} negyedóra", (
        f"{toltes} százalékról indulva {want} negyedóra kellene, ez jött: {out.strip()!r}"
    )


def check_sample(solution, stdout):
    """20 százalékról 6 negyedóra"""
    _expect(20, 6)


def check_exact(solution, stdout):
    """25 százalékról pontosan 100 lesz: 5 negyedóra"""
    _expect(25, 5)


def check_full(solution, stdout):
    """a már tele akkumulátor: 0 negyedóra"""
    _expect(100, 0)
