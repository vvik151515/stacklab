"""F1 pb-csere: a szükséges sebességnél lassabb láncszemek."""


def _slow(solution, chain, size, hours, want):
    got = solution.cserelendo(dict(chain), size, hours)
    assert got == want, f"cserelendo({chain}, {size}, {hours}) eredménye {want} kellene, de {got!r} lett"


def check_shown(solution, stdout):
    """a mentés a szövegből"""
    _slow(solution, {"forráslemez": 500, "hálózat": 125, "céllemez": 200}, 6000000, 8, ["hálózat", "céllemez"])


def check_none(solution, stdout):
    """minden elég gyors"""
    _slow(solution, {"lemez": 300, "hálózat": 1250}, 3600000, 5, [])


def check_exact(solution, stdout):
    """az éppen elég gyorsat nem kell cserélni"""
    _slow(solution, {"a": 100, "b": 99, "c": 101}, 360000, 1, ["b"])
    _slow(solution, {"a": 208.2, "b": 208.4}, 6000000, 8, ["a"])


def check_order(solution, stdout):
    """a szótár sorrendjében"""
    _slow(solution, {"z": 10, "m": 90, "a": 5}, 360000, 2, ["z", "a"])
