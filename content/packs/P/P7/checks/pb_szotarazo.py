"""P7 pb-szotarazo: keresés kulcs alapján, hiányzó szóval és nagybetűvel."""

# ruff: noqa: F821 - the check runner provides run_program

STDIN = "alma\nKörte\nbarack\n\n"


def _answers(stdin):
    out = run_program(stdin).replace("Szó (üres: vége): ", "\n")
    return [line.split(":")[-1].strip() for line in out.splitlines() if line.strip()]


def check_known(solution, stdout):
    """ismert szavak"""
    for word, want in (("alma", "apple"), ("körte", "pear"), ("szilva", "plum")):
        got = _answers(f"{word}\n\n")
        assert want in " ".join(got), f"{word!r} után {want!r} kellene, ez jött: {got}"


def check_unknown(solution, stdout):
    """ami nincs a szótárban"""
    got = " ".join(_answers("barack\n\n"))
    assert "nincs benne" in got, f"'barack' után 'nincs benne' kellene, ez jött: {got!r}"


def check_capital(solution, stdout):
    """nagybetűs szó"""
    got = " ".join(_answers("SzILVA\n\n"))
    assert "plum" in got, f"'SzILVA' után 'plum' kellene, ez jött: {got!r}"


def check_more(solution, stdout):
    """több szó egymás után, a hiányzó után is folytatja"""
    got = " ".join(_answers("barack\nalma\nkörte\n\n"))
    places = [got.find(want) for want in ("nincs benne", "apple", "pear")]
    assert -1 not in places and places == sorted(places), (
        f"a 'barack', 'alma', 'körte' sorra 'nincs benne', 'apple', 'pear' kellene, ez jött: {got!r}"
    )
