"""M1 pb-darabol: a kettőspont és a pontosvessző is önálló darab."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_new_marks(solution, stdout):
    """kettőspont és pontosvessző külön darab"""
    _eq(solution.darabol("Figyelem: a lemez 95%-on áll."), ["figyelem", ":", "a", "lemez", "95%-on", "áll", "."], "darabol('Figyelem: a lemez 95%-on áll.')")
    _eq(solution.darabol("Leállt; újraindul"), ["leállt", ";", "újraindul"], "darabol('Leállt; újraindul')")


def check_old_marks(solution, stdout):
    """a négy régi írásjel ugyanúgy működik"""
    _eq(solution.darabol("Kész? Igen, elindult!"), ["kész", "?", "igen", ",", "elindult", "!"], "darabol('Kész? Igen, elindult!')")
