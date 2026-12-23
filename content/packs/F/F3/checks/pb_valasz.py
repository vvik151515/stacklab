"""F3 pb-valasz: bájtban érkező válasz összehasonlítása."""


def check_ok(solution, stdout):
    """az OK válasz rendben van"""
    got = solution.rendben(b"OK")
    assert got == True, f"rendben(b'OK') értéke True kellene, de {got!r} lett"  # noqa: E712 - a helper may return any true value


def check_other(solution, stdout):
    """más válasz nincs rendben"""
    for data in (b"HIBA", b"", b"ok", "nem OK, túlterhelés".encode()):
        got = solution.rendben(data)
        assert not got, f"rendben({data!r}) hamis kellene, de {got!r} lett"
