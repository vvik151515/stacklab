"""D3 pb-honapperc: a perc helyén ne a hónap álljon."""


def _case(solution, sorok, want):
    got = solution.jelentes(sorok)
    assert got == want, f"{sorok}: {want} kellene, ez jött: {got}"


def check_march(solution, stdout):
    """a három márciusi mérés"""
    _case(solution, ["2026-03-28 08:00", "2026-03-28 08:25", "2026-03-28 09:10"], ["03.28. 08:00", "03.28. 08:25", "03.28. 09:10"])


def check_others(solution, stdout):
    """más hónapok, és a hónappal egyező perc"""
    _case(solution, ["2026-04-01 00:59", "2026-12-31 23:12", "2027-01-02 10:01"], ["04.01. 00:59", "12.31. 23:12", "01.02. 10:01"])
    _case(solution, [], [])
