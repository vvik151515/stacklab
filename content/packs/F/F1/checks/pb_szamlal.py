"""F1 pb-szamlal: gyorsítótár, amely a lassú olvasásokat is számolja."""

# ruff: noqa: F821 - the check runner provides run_with


def _expect(out, osszeg, lassu):
    got = [line.strip() for line in out.splitlines() if line.strip()]
    want = [f"Összesen: {osszeg}", f"Lassú olvasások: {lassu}"]
    assert got == want, f"{want} kellene, ez jött: {got}"


def check_sample(solution, stdout):
    """a program eredeti rendeléslistája"""
    _expect(stdout, 32, 2)


def check_other(solution, stdout):
    """sok ismétlődés, mindhárom termék"""
    lista = ["anya", "anya", "alátét", "anya", "csavar", "alátét"]
    _expect(run_with({"rendelesek": lista})[1], 42, 3)


def check_single(solution, stdout):
    """egyetlen termék többször"""
    _expect(run_with({"rendelesek": ["alátét", "alátét"]})[1], 6, 1)


def check_none(solution, stdout):
    """nincs rendelés"""
    _expect(run_with({"rendelesek": []})[1], 0, 0)
