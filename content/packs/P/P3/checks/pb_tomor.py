"""P3 pb-tomor: egy érték kiválasztása helyett két külön teendő."""

# ruff: noqa: F821 - the check runner provides run_program
STDIN = "abc\n"


def check_numbers(solution, stdout):
    """számnál minden a régi: a beírt 0 is érvényes válaszidő"""
    for typed, ms in (("120", 120), ("0", 0), (" 7 ", 7)):
        out = run_program(f"{typed}\n")
        assert f"Válaszidő: {ms} ms" in out, f"{typed!r} bemenetre a Válaszidő: {ms} ms sor kell"
        assert "Hibás" not in out, f"a(z) {typed!r} érvényes mérés, mégis hibásnak mondja"


def check_mistyped(solution, stdout):
    """elgépelt adatnál a beírt szöveg jelenik meg, válaszidő nem"""
    for typed in ("abc", "12o", "-5"):
        out = run_program(f"{typed}\n")
        assert f"Hibás adat: {typed}" in out, f"{typed!r} bemenetre a Hibás adat: {typed} sor kell"
        assert "Válaszidő:" not in out, f"{typed!r} bemenetre továbbra is válaszidőt ír ki"
