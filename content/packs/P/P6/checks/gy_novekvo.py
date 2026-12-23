"""P6 gy-novekvo: minden mérés nagyobb-e az előzőnél."""


def _expect(solution, meresek, want):
    copy = list(meresek)
    got = solution.folyamatosan_no(meresek)
    assert got is want, f"folyamatosan_no({copy}) értéke {want} kellene, de {got!r} lett"
    assert meresek == copy, "a függvény megváltoztatta a kapott listát"


def check_growing(solution, stdout):
    """végig növekvő sorozatok"""
    _expect(solution, [365, 380, 401, 420], True)
    _expect(solution, [1, 2], True)


def check_drop(solution, stdout):
    """visszaesés középen, az elején és a végén"""
    _expect(solution, [365, 380, 371, 420], False)
    _expect(solution, [365, 360, 371, 420], False)
    _expect(solution, [365, 380, 401, 400], False)


def check_equal(solution, stdout):
    """ha egy nap nem változott, az nem növekedés"""
    _expect(solution, [365, 365, 380], False)


def check_short(solution, stdout):
    """egyetlen mérés és üres lista: nincs mihez hasonlítani"""
    _expect(solution, [365], False)
    _expect(solution, [], False)
