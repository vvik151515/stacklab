"""F1 gy-aramszunet: memória és lemez egy eseménynaplóból."""


def _state(solution, events, memory, disk):
    got = solution.allapot(list(events))
    assert isinstance(got, tuple) and len(got) == 2, f"két listát tartalmazó tuple kellene, de {got!r} lett"
    seen, stored = got
    assert seen == memory, f"{events}\na program ezt látja: {memory}, de nálad {seen!r}"
    assert stored == disk, f"{events}\na lemezen ez van: {disk}, de nálad {stored!r}"


WRITE, FLUSH, CRASH = "ír", ("kiürít", ""), ("áramszünet", "")


def check_example(solution, stdout):
    """a kiinduló példa"""
    events = [(WRITE, "a.txt"), FLUSH, (WRITE, "b.txt"), ("töröl", "a.txt"), CRASH, (WRITE, "c.txt")]
    _state(solution, events, ["a.txt", "c.txt"], ["a.txt"])


def check_empty(solution, stdout):
    """üres napló, és áramszünet az elején"""
    _state(solution, [], [], [])
    _state(solution, [CRASH, (WRITE, "a")], ["a"], [])


def check_unflushed(solution, stdout):
    """kiürítés nélkül semmi sincs a lemezen"""
    _state(solution, [(WRITE, "b"), (WRITE, "a")], ["a", "b"], [])
    _state(solution, [(WRITE, "b"), CRASH], [], [])


def check_after_flush(solution, stdout):
    """ami a kiürítés után történik, nem változtat a lemezen"""
    _state(solution, [(WRITE, "a"), FLUSH, (WRITE, "b"), ("töröl", "a")], ["b"], ["a"])


def check_after_crash(solution, stdout):
    """ami az áramszünet után történik, nem változtat a lemezen"""
    _state(solution, [(WRITE, "a"), FLUSH, CRASH, (WRITE, "b"), ("töröl", "a")], ["b"], ["a"])


def check_deleted(solution, stdout):
    """a kiürített törlés a lemezen is látszik"""
    _state(solution, [(WRITE, "a"), (WRITE, "b"), FLUSH, ("töröl", "a"), FLUSH, CRASH], ["b"], ["b"])


def check_twice(solution, stdout):
    """kétszer írt és nem létező fájl"""
    _state(solution, [(WRITE, "a"), (WRITE, "a"), ("töröl", "a"), ("töröl", "x"), FLUSH], [], [])
