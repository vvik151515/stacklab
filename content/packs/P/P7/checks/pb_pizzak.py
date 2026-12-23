"""P7 pb-pizzak: számlálás előre nem ismert értékekkel."""

# ruff: noqa: F821 - the check runner provides run_with


def _lines(out):
    return [line.strip() for line in out.splitlines() if line.strip()]


def check_sample(solution, stdout):
    """a példa este"""
    want = ["margherita: 3", "sonkás: 2", "gombás: 1"]
    assert _lines(stdout) == want, f"{want} kellene, ez jött: {_lines(stdout)}"


def check_other(solution, stdout):
    """más pizzák, más sorrend"""
    got = _lines(run_with({"rendelesek": ["hawaii", "négysajtos", "négysajtos", "négysajtos"]})[1])
    assert got == ["hawaii: 1", "négysajtos: 3"], f"'hawaii: 1' és 'négysajtos: 3' kellene, ez jött: {got}"


def check_empty(solution, stdout):
    """egyetlen rendelés sem jött"""
    got = _lines(run_with({"rendelesek": []})[1])
    assert got == [], f"üres listánál nincs mit kiírni, de ez jött: {got}"
