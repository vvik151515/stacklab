"""P2 pb-szelet: két szelet határai."""


def _expect(name, date, ending):
    _, out = run_with({"fajl": name})  # noqa: F821 - the check runner provides it
    assert out.splitlines() == [date, ending], f"{name}: {date} és {ending} kellene, ez jött: {out.splitlines()}"


def check_sample(solution, stdout):
    """mentes-2026-12-22.log"""
    _expect("mentes-2026-12-22.log", "2026-12-22", "log")


def check_other(solution, stdout):
    """naplok-2025-01-31.txt"""
    _expect("naplok-2025-01-31.txt", "2025-01-31", "txt")
