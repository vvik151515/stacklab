"""P2 pb-terheles: a sor utolsó adata számként."""

# ruff: noqa: F821 - the check runner provides run_with


def _expect(sor, want):
    _, out = run_with({"sor": sor})
    assert out.strip() == f"Terhelés: {want}%", f"{sor!r}: Terhelés: {want}% kellene, ez jött: {out.strip()!r}"


def check_sample(solution, stdout):
    """load=0.75: 75%"""
    _expect("web01 uptime=864000 load=0.75", 75)


def check_other(solution, stdout):
    """más hosszú névvel, üzemidővel és terheléssel is jó"""
    _expect("mentes-szerver uptime=90 load=1.5", 150)
    _expect("db1 uptime=1200450 load=0.125", 12)
    _expect("a uptime=5 load=2", 200)
