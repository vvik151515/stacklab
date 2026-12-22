"""P1 pb-hiba: két elírt név."""


def check_output(solution, stdout):
    """Szabad: 135 GB"""
    assert stdout.strip() == "Szabad: 135 GB", f"'Szabad: 135 GB' kellene, ez jött: {stdout.strip()!r}"


def check_other(solution, stdout):
    """más mérettel is jó: 800 GB-ból 435 GB szabad"""
    _, out = run_with({"meret_gb": 800})  # noqa: F821 - the check runner provides it
    assert out.strip() == "Szabad: 435 GB", f"800 GB-os lemeznél 435 kellene, ez jött: {out.strip()!r}"
