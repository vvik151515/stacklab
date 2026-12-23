"""P3 pb-meres: két mérés eltérése egy tűréshez képest."""

# ruff: noqa: F821 - the check runner provides decides and run_with


def _expect(regi, uj, want):
    _, out = run_with({"regi": regi, "uj": uj})
    decides(out, want, ("True", "False"), f"régi {regi}, új {uj}")


def check_small(solution, stdout):
    """néhány tized eltérés: True, mindkét irányban"""
    _expect(365.2, 365.4, "True")
    _expect(365.4, 365.2, "True")


def check_large(solution, stdout):
    """nagy eltérés: False, akkor is, ha a foglaltság csökkent"""
    _expect(100.0, 140.0, "False")
    _expect(140.0, 100.0, "False")


def check_limit(solution, stdout):
    """pontosan fél GB: már nem kisebb 0,5-nél"""
    _expect(10.0, 10.5, "False")
    _expect(10.5, 10.0, "False")
