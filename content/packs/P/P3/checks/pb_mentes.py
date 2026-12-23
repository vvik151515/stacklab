"""P3 pb-mentes: egy pontos határ és egy új eset."""

# ruff: noqa: F821 - the check runner provides decides and run_with
ALL = ("Indulhat a mentés.", "Kevés a hely.", "Törölj régi mentéseket!")


def _expect(gb, want):
    _, out = run_with({"szabad_gb": gb})
    decides(out, want, ALL, f"{gb} GB szabad hely")


def check_enough(solution, stdout):
    """20 GB-tól indulhat a mentés"""
    _expect(21, ALL[0])
    _expect(20, ALL[0])


def check_little(solution, stdout):
    """5 és 20 GB között kevés a hely"""
    _expect(19, ALL[1])
    _expect(5, ALL[1])


def check_least(solution, stdout):
    """5 GB alatt törölni kell"""
    _expect(4, ALL[2])
    _expect(0, ALL[2])
