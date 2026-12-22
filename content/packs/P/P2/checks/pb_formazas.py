"""P2 pb-formazas: szélesség és tizedesjegy."""


def _expect(name, load, want):
    _, out = run_with({"szerver": name, "terheles": load})  # noqa: F821 - the check runner provides it
    assert out.rstrip("\n") == want, f"{name}, {load}: {want!r} kellene, ez jött: {out.rstrip()!r}"


def check_sample(solution, stdout):
    """db01, 63.4571"""
    _expect("db01", 63.4571, "db01      63.5%")


def check_other(solution, stdout):
    """hosszabb névvel is egymás alá kerül: web-lan02, 7.0"""
    _expect("web-lan02", 7.0, "web-lan02 7.0%")
