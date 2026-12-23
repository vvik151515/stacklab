"""P7 gy-visszajaro: visszajáró pénz címletenként, szótárban."""


def _expect(solution, ar, bedobott, want):
    got = solution.visszajaro(ar, bedobott)
    assert got == want and type(got) is type(want), (
        f"visszajaro({ar}, {bedobott}) értéke {want!r} kellene, de {got!r} lett"
    )


def check_example(solution, stdout):
    """a feladat példája és több egyforma címlet"""
    _expect(solution, 3480, 5000, {1000: 1, 500: 1, 20: 1})
    _expect(solution, 100, 500, {200: 2})


def check_nothing(solution, stdout):
    """pontos összeg: üres szótár, nem None"""
    _expect(solution, 500, 500, {})


def check_too_little(solution, stdout):
    """kevés pénz: None"""
    _expect(solution, 500, 200, None)
    _expect(solution, 505, 500, None)


def check_fewest(solution, stdout):
    """nagy összeg, a legkevesebb darabbal"""
    _expect(solution, 5, 20000, {10000: 1, 5000: 1, 2000: 2, 500: 1, 200: 2, 50: 1, 20: 2, 5: 1})


def check_only_given(solution, stdout):
    """nulla darabos címlet nem szerepel"""
    got = solution.visszajaro(995, 1000)
    assert got == {5: 1}, f"visszajaro(995, 1000) értéke {{5: 1}} kellene, de {got!r} lett"
