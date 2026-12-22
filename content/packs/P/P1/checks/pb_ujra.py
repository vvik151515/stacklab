"""P1 pb-ujra: növelés és újraszámolás."""


def _expect(out, before, after):
    lines = out.splitlines()
    assert f"Előtte: {before} GB" in lines, f"az első kiírás maradjon meg: 'Előtte: {before} GB'"
    assert f"Utána: {after} GB" in lines, f"'Utána: {after} GB' kellene, ez jött: {lines[1:]}"


def check_after(solution, stdout):
    """200 GB, 120 foglalt: utána 50 GB szabad"""
    _expect(stdout, 80, 50)


def check_other(solution, stdout):
    """1000 GB, 100 foglalt: utána 870 GB szabad"""
    _, out = run_with({"meret_gb": 1000, "foglalt_gb": 100})  # noqa: F821 - the check runner provides it
    _expect(out, 900, 870)
