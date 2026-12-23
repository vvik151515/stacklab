"""P4 pb-negyedora: indulások egy órán belül."""

# ruff: noqa: F821 - the check runner provides run_with


def _expect(ora, koz, want):
    _, out = run_with({"ora": ora, "koz": koz})
    assert out.split() == want, f"{ora} óra, {koz} percenként: {want} kellene, ez jött: {out.split()}"


def check_sample(solution, stdout):
    """8 óra, 15 percenként"""
    _expect(8, 15, ["08:00", "08:15", "08:30", "08:45"])


def check_other(solution, stdout):
    """más óra és járatköz"""
    _expect(14, 20, ["14:00", "14:20", "14:40"])
    _expect(6, 25, ["06:00", "06:25", "06:50"])
