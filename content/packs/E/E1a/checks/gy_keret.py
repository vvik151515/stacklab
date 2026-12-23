"""E1a gy-keret: a legkisebb példa keresése számlálóval és kerettel."""


def _run(solution, items, faulty, *limit):
    """(az eredmény, a valódi hívások száma)"""
    calls = []

    def watched(part):
        calls.append(list(part))
        return faulty(part)

    return solution.legkisebb(items, watched, *limit), len(calls)


def _pair(part):
    return 8 in part and 1 in part


def _judge(solution, items, faulty, want, *limit):
    got, calls = _run(solution, list(items), faulty, *limit)
    text = f"legkisebb({items}, …{''.join(f', {n}' for n in limit)})"
    assert got == want, f"{text} értéke {want!r} kellene, de {got!r} lett"
    assert calls == want[1], f"{text}: a függvény {want[1]} próbát mond, valójában {calls} volt"


def check_unlimited(solution, stdout):
    """keret nélkül a legkisebb lista és a próbák száma"""
    _judge(solution, [5, 8, 3, 9, 1], _pair, ([8, 1], 6))
    _judge(solution, [8, 1], _pair, ([8, 1], 3))


def check_not_faulty(solution, stdout):
    """ha az eredeti lista sem hibás"""
    _judge(solution, [5, 3], _pair, (None, 1))
    _judge(solution, [5, 3], _pair, (None, 1), 4)


def check_limit(solution, stdout):
    """a keret az első próbát is számolja, és pontosan annyit enged"""
    _judge(solution, [5, 8, 3, 9, 1], _pair, ([5, 8, 3, 9, 1], 1), 1)
    _judge(solution, [5, 8, 3, 9, 1], _pair, ([8, 3, 9, 1], 2), 2)
    _judge(solution, [5, 8, 3, 9, 1], _pair, ([8, 9, 1], 4), 4)
    _judge(solution, [5, 8, 3, 9, 1], _pair, ([8, 1], 6), 50)


def check_untouched(solution, stdout):
    """a hívó listája nem változik"""
    items = [5, 8, 3, 9, 1]
    solution.legkisebb(items, _pair)
    assert items == [5, 8, 3, 9, 1], f"a hívó listája megváltozott: {items}"
