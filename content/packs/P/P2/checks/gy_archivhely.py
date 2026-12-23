"""P2 gy-archivhely: magyar dátum, évenkénti mappa, kisbetűs név."""

# ruff: noqa: F821 - the check runner provides run_program
STDIN = "/var/log/nginx/access.log\n2026.12.22.\n"


def _expect(path, date, want):
    out = run_program(f"{path}\n{date}\n")
    got = out[out.rfind("Új hely:") :].rstrip("\n") if "Új hely:" in out else out.strip()
    assert got == f"Új hely: {want}", f"{path!r} és {date!r}: Új hely: {want} kellene, ez jött: {got!r}"


def check_sample(solution, stdout):
    """access.log és 2026.12.22."""
    _expect("/var/log/nginx/access.log", "2026.12.22.", "/archiv/2026/access-2026-12-22.log")


def check_year(solution, stdout):
    """a mappa a beírt év"""
    _expect("/tmp/a.txt", "2025.01.31.", "/archiv/2025/a-2025-01-31.txt")


def check_case(solution, stdout):
    """kisbetűs név, a benne álló pont megmarad"""
    _expect(" /srv/App.PROD.Log ", " 2026.02.03. ", "/archiv/2026/app.prod-2026-02-03.log")
