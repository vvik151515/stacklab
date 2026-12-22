"""P2 pb-kereses: az utolsó pont helye."""


def _expect(name, want):
    _, out = run_with({"fajl": name})  # noqa: F821 - the check runner provides it
    assert out.strip() == want, f"{name}: {want} kellene, ez jött: {out.strip()!r}"


def check_sample(solution, stdout):
    """jelentes.2026.pdf"""
    _expect("jelentes.2026.pdf", "jelentes.2026")


def check_other(solution, stdout):
    """egy és három ponttal is"""
    _expect("naplo.txt", "naplo")
    _expect("web01.lan.mentes.json", "web01.lan.mentes")
