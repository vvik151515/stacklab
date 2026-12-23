"""P3 gy-protokoll: a portbesoroló megváltozott bemenettel."""

# ruff: noqa: F821 - the check runner provides run_program
STDIN = "443/tcp\n"


def _expect(text, want):
    try:
        out = run_program(f"{text}\n")
    except ValueError:
        raise AssertionError(f"a {text!r} bemenetre leáll a program: az int() előtt derüljön ki, hogy szám-e") from None
    got = [line.split("Kategória:")[1].strip() for line in out.splitlines() if "Kategória:" in line]
    assert got == [want], f"{text!r} után ezt vártam: 'Kategória: {want}', de ez jött: {out.strip()!r}"


def check_with_protocol(solution, stdout):
    """port és protokoll, bármilyen betűkkel"""
    _expect("443/tcp", "rendszerport (tcp)")
    _expect("53/UDP", "rendszerport (udp)")
    _expect("8080/Tcp", "regisztrált port (tcp)")


def check_without_protocol(solution, stdout):
    """protokoll nélkül tcp: a régi bemenetek is működnek"""
    _expect("443", "rendszerport (tcp)")
    _expect("49152", "dinamikus port (tcp)")


def check_limits(solution, stdout):
    """a sávok határai nem változtak"""
    cases = ((0, "rendszerport"), (1023, "rendszerport"), (1024, "regisztrált port"), (49151, "regisztrált port"))
    for port, want in (*cases, (49152, "dinamikus port"), (65535, "dinamikus port")):
        _expect(f"{port}/udp", f"{want} (udp)")
    _expect("65536/udp", "érvénytelen")


def check_invalid(solution, stdout):
    """rossz protokoll vagy rossz port: érvénytelen, protokoll nélkül"""
    for text in ("443/icmp", "443/", "https/tcp", "/tcp", "-1/tcp", ""):
        _expect(text, "érvénytelen")
