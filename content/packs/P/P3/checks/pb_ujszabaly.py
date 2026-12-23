"""P3 pb-ujszabaly: egy új fokozat a láncba, és egy második, független szabály mellé."""

# ruff: noqa: F821 - the check runner provides run_with
CALL = "Hívd az ügyeletest!"


def _expect(szazalek, eles, *want):
    _, out = run_with({"szazalek": szazalek, "eles": eles})
    got = [line.strip() for line in out.splitlines() if line.strip()]
    kind = "éles" if eles else "nem éles"
    assert got == list(want), f"{szazalek}%, {kind} gép: ezt vártam: {list(want)!r}; ez jött: {got!r}"


def check_new_stage(solution, stdout):
    """95%-tól MEGTELT, alatta marad a KRITIKUS"""
    _expect(96, False, "MEGTELT")
    _expect(95, False, "MEGTELT")
    _expect(94, False, "KRITIKUS")


def check_old_stages(solution, stdout):
    """a régi sávok nem változtak"""
    for szazalek, want in ((90, "KRITIKUS"), (89, "FIGYELEM"), (80, "FIGYELEM"), (79, "OK")):
        _expect(szazalek, False, want)


def check_call(solution, stdout):
    """éles gépnél az állapot után az ügyeletes sora is megjelenik, ha az állapot nem OK"""
    for szazalek, want in ((96, "MEGTELT"), (90, "KRITIKUS"), (80, "FIGYELEM")):
        _expect(szazalek, True, want, CALL)


def check_no_call(solution, stdout):
    """OK állapotnál éles gépnél sincs hívás"""
    _expect(79, True, "OK")
