"""P3 v-naplo: a teendőt a szint dönti el, nem az üzenet szövege."""

STDIN = "2026-12-22 03:14:07 ERROR disk full on /var\n"


def _run(*answers):
    return run_program("".join(f"{a}\n" for a in answers))  # noqa: F821 - the check runner provides it


def _expect(line, want):
    got = _run(line)
    known = ("RIASZTÁS", "FIGYELEM", "Rendben, nincs teendő.", "Üres sor, nincs teendő.")
    assert want in got, f"{line!r} után ezt vártam: {want!r}, de ez jött: {got.strip()!r}"
    others = [k for k in known if k in got and not want.startswith(k)]
    assert not others, f"{line!r} után csak egy döntés jelenhet meg, de ez is ott van: {others}"


def check_alarm(solution, stdout):
    """ERROR és CRITICAL: riasztás"""
    _expect("2026-12-22 03:14:07 ERROR disk full on /var", "RIASZTÁS 03:14:07: ERROR disk full on /var")
    _expect("2026-12-22 23:59:01 CRITICAL db01 not responding", "RIASZTÁS 23:59:01: CRITICAL db01 not responding")


def check_warning(solution, stdout):
    """WARN: csak lemezről szóló üzenetnél figyelem"""
    _expect("2026-12-22 08:00:00 WARN Disk usage 91%", "FIGYELEM 08:00:00: WARN Disk usage 91%")
    _expect("2026-12-22 08:00:00 WARN DISK full", "FIGYELEM 08:00:00: WARN DISK full")
    _expect("2026-12-22 08:00:00 WARN diskette missing", "FIGYELEM 08:00:00: WARN diskette missing")
    _expect("2026-12-22 08:00:00 WARN backup took 3412 s", "Rendben, nincs teendő.")


def check_level_by_place(solution, stdout):
    """az üzenetben szereplő ERROR, CRITICAL vagy WARN nem szint"""
    for message in ("previous ERROR resolved", "NO_ERRORS found", "last CRITICAL alarm closed", "previous WARN disk resolved"):
        _expect(f"2026-12-22 03:14:07 INFO {message}", "Rendben, nincs teendő.")
    _expect("2026-12-22 03:14:07 WARN old ERROR about disk", "FIGYELEM 03:14:07: WARN old ERROR about disk")


def check_empty(solution, stdout):
    """üres sor és csupa szóköz"""
    for line in ("", "    "):
        _expect(line, "Üres sor, nincs teendő.")
