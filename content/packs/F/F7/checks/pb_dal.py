"""F7 pb-dal: divmod és zfill."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_time(solution, stdout):
    """perc és két számjegyű másodperc"""
    for mp, want in ((200, "3:20"), (185, "3:05"), (59, "0:59"), (60, "1:00"), (0, "0:00"), (3725, "62:05")):
        _eq(solution.ido(mp), want, f"ido({mp})")
