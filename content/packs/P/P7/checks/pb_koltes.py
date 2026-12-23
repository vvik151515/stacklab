"""P7 pb-koltes: részösszeg kategóriánként, rendezve."""

# ruff: noqa: F821 - the check runner provides run_with


def _lines(out):
    return [line.strip() for line in out.splitlines() if line.strip()]


def check_sample(solution, stdout):
    """a példa kiadásai"""
    want = ["élelmiszer: 18200 Ft", "utazás: 9500 Ft", "mozi: 6100 Ft"]
    assert _lines(stdout) == want, f"{want} kellene, ez jött: {_lines(stdout)}"


def check_ties(solution, stdout):
    """egyforma összegnél név szerint"""
    spent = [("ruha", 500), ("lakás", 900), ("könyv", 200), ("könyv", 300)]
    got = _lines(run_with({"kiadasok": spent})[1])
    want = ["lakás: 900 Ft", "könyv: 500 Ft", "ruha: 500 Ft"]
    assert got == want, f"a {spent} kiadásokra {want} kellene, ez jött: {got}"
