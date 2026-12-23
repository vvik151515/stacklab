"""P2 gy-archiv: név és kiterjesztés egy útvonalból, közéjük a dátum."""

# ruff: noqa: F821 - the check runner provides run_program
STDIN = "/var/log/nginx/access.log\n2026-12-22\n"


def _expect(path, date, want):
    out = run_program(f"{path}\n{date}\n")
    got = out[out.rfind("Új név:") :].rstrip("\n") if "Új név:" in out else out.strip()
    assert got == f"Új név: {want}", f"{path!r} és {date!r}: Új név: {want} kellene, ez jött: {got!r}"


def check_sample(solution, stdout):
    """access.log és 2026-12-22"""
    _expect("/var/log/nginx/access.log", "2026-12-22", "access-2026-12-22.log")


def check_lengths(solution, stdout):
    """más hosszú mappával, névvel és kiterjesztéssel is jó"""
    _expect("/tmp/a.txt", "2025-01-31", "a-2025-01-31.txt")
    _expect("/srv/mentes/havi/osszesito.json", "2026-02-03", "osszesito-2026-02-03.json")


def check_dots(solution, stdout):
    """a névben és a mappában álló pont nem zavarja"""
    _expect("/opt/app.d/app.prod.log", "2026-12-22", "app.prod-2026-12-22.log")


def check_spaces(solution, stdout):
    """a válaszok szélén álló szóköz nem kerül a névbe"""
    _expect("  /tmp/a.txt  ", " 2025-01-31 ", "a-2025-01-31.txt")
