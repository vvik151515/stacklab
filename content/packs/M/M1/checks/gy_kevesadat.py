"""M1 gy-kevesadat: jóslás csak elég adatból."""

NAPOK = ["esős", "esős", "napos", "esős", "napos", "esős", "felhős", "esős", "esős", "jégeső", "napos"]
MODELL = {
    "esős": {"esős": 2, "napos": 2, "felhős": 1, "jégeső": 1},
    "napos": {"esős": 2, "napos": 3},
    "jégeső": {"napos": 1},
    "ködös": {"ködös": 4},
}


def _eq(solution, args, want, note=""):
    got = solution.varhato(MODELL, *args)
    call = ", ".join(repr(a) for a in args)
    assert got == want, f"varhato(modell, {call}) értéke {want!r} kellene, de {got!r} lett{note}; a modell: {MODELL}"


def check_too_few(solution, stdout):
    """kevés vagy semmi adat"""
    _eq(solution, ("jégeső", 0.25), None)
    _eq(solution, ("ködös", 0.25), None, " (csak négy feljegyzés van)")
    _eq(solution, ("szeles", 0.25), None, " (ismeretlen idő)")


def check_enough(solution, stdout):
    """elég adatnál a régi eredmény"""
    _eq(solution, ("esős", 0.3), ["esős", "napos"])
    _eq(solution, ("napos", 0.4), ["napos", "esős"], " (öt feljegyzés már elég)")


def check_empty_means_nothing_likely(solution, stdout):
    """van adat, de semmi sem elég esélyes"""
    _eq(solution, ("esős", 0.9), [])


def check_own_limit(solution, stdout):
    """a küszöb átállítható"""
    _eq(solution, ("jégeső", 0.25, 1), ["napos"])
    _eq(solution, ("napos", 0.25, 6), None)


def check_old_parts(solution, stdout):
    """a tanítás és az esély nem romlott el"""
    got = solution.tanit(NAPOK)
    want = {
        "esős": {"esős": 2, "napos": 2, "felhős": 1, "jégeső": 1},
        "napos": {"esős": 2},
        "felhős": {"esős": 1},
        "jégeső": {"napos": 1},
    }
    assert got == want, f"a tanit eredménye megváltozott: {got}"
    assert solution.esely(MODELL, "napos", "napos") == 0.6, "az esely eredménye megváltozott"
