"""P3 pb-ugyfel: tartomány, amelynek csak az alsó határa tartozik bele."""

# ruff: noqa: F821 - the check runner provides decides and run_with


def _expect(ora, want):
    _, out = run_with({"ora": ora})
    decides(out, want, ("True", "False"), f"{ora} óra")


def check_open(solution, stdout):
    """8, 12 és 16 óra: True"""
    for ora in (8, 12, 16):
        _expect(ora, "True")


def check_closed(solution, stdout):
    """7, 17 és 22 óra: False"""
    for ora in (7, 17, 22):
        _expect(ora, "False")
