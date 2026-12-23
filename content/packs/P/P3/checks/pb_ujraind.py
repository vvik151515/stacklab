"""P3 pb-ujraind: egy szabály egyetlen feltételben."""

# ruff: noqa: F821 - the check runner provides decides and run_with
YES, NO = "Újraindítható.", "Várni kell."


def _expect(zarolva, tartalek, ora, want):
    _, out = run_with({"zarolva": zarolva, "tartalek": tartalek, "ora": ora})
    decides(out, want, (YES, NO), f"zárolva: {zarolva}, tartalék: {tartalek}, óra: {ora}")


def check_night(solution, stdout):
    """éjszaka szabad, 5 órától már nem"""
    _expect(False, False, 3, YES)
    _expect(False, False, 4, YES)
    _expect(False, False, 5, NO)
    _expect(False, False, 14, NO)


def check_spare(solution, stdout):
    """tartalék gép bármikor"""
    _expect(False, True, 14, YES)
    _expect(False, True, 3, YES)


def check_locked(solution, stdout):
    """zárolt gép soha, éjszaka sem"""
    _expect(True, False, 3, NO)
    _expect(True, True, 3, NO)
    _expect(True, True, 14, NO)
