"""P3 pb-szuro: két panasz egy naplószűrőre."""

# ruff: noqa: F821 - the check runner provides decides and run_program
STDIN = "backup: Error 17 on db01\n"
YES, NO = "Teendő van.", "Nincs teendő."


def _expect(line, want):
    decides(run_program(f"{line}\n"), want, (YES, NO), repr(line))


def check_case(solution, stdout):
    """error, Error és ERROR: mind teendő"""
    for line in ("backup: Error 17 on db01", "ERROR disk full", "error in line 4"):
        _expect(line, YES)


def check_resolved(solution, stdout):
    """a megoldott hiba nem teendő, bármilyen betűkkel írva"""
    for line in ("Error 17 RESOLVED by admin", "resolved: ERROR 5", "error 3 Resolved"):
        _expect(line, NO)


def check_others(solution, stdout):
    """hiba nélküli sor: nincs teendő"""
    _expect("backup finished", NO)
    _expect("ticket resolved", NO)
