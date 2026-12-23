"""P7 pb-utvonal: olvasás szótárban lévő szótárból és listából."""

# ruff: noqa: F821 - the check runner provides run_with


def _lines(out):
    return [line.strip() for line in out.splitlines() if line.strip()]


def check_sample(solution, stdout):
    """a példa rendelése"""
    want = ["Város: Pécs", "Első tétel: lámpa", "Végösszeg: 20600"]
    assert _lines(stdout) == want, f"{want} kellene, ez jött: {_lines(stdout)}"


def check_other(solution, stdout):
    """más vevő, egy és három tétel"""
    one = {"vevo": {"nev": "Nagy Béla", "varos": "Győr"}, "tetelek": [{"aru": "szék", "db": 6, "ar": 5000}]}
    more = {
        "vevo": {"nev": "Tóth Éva", "varos": "Eger"},
        "tetelek": [
            {"aru": "toll", "db": 10, "ar": 100},
            {"aru": "füzet", "db": 3, "ar": 400},
            {"aru": "radír", "db": 1, "ar": 150},
        ],
    }
    for order, want in (
        (one, ["Város: Győr", "Első tétel: szék", "Végösszeg: 30000"]),
        (more, ["Város: Eger", "Első tétel: toll", "Végösszeg: 2350"]),
    ):
        got = _lines(run_with({"rendeles": order})[1])
        assert got == want, f"másik rendelésnél {want} kellene, ez jött: {got}"
