"""E2a pb-keverek: ellenpélda a törtek összegére, aztán javítás."""

from decimal import Decimal


def _received(reszek):
    osszeg = 0
    for resz in reszek:
        osszeg += resz
    return osszeg == 1


def check_counterexample(solution, stdout):
    """az ellenpélda a leírás szerint teljes, a kapott függvény mégis visszautasítja"""
    reszek = list(solution.ellenpelda)
    assert reszek, "az ellenpelda lista üres"
    pontos = [Decimal(str(resz)) for resz in reszek]
    assert all(resz > 0 and resz == round(resz, 2) for resz in pontos), (
        f"a leírás szerint pozitív, legfeljebb két tizedesjegyű számok kellenek, ez pedig: {reszek!r}"
    )
    assert sum(pontos) == 1, f"az {reszek!r} összege kézzel számolva {sum(pontos)}, tehát ez nem teljes keverék"
    assert not _received(reszek), (
        f"az {reszek!r} listára a kapott függvény is True értéket ad, ez még nem ellenpélda; próbálj más számokat vagy más sorrendet"
    )


def check_full(solution, stdout):
    """a teljes keverékeket elfogadja"""
    for reszek in (
        [1],
        [0.5, 0.5],
        [0.7, 0.2, 0.1],
        [0.1] * 10,
        [0.01, 0.29, 0.7],
        [0.01, 0.42, 0.57],
        [0.36, 0.05, 0.02, 0.57],
    ):
        assert solution.teljes(list(reszek)), f"teljes({reszek!r}) értéke True kellene, mert az összeg pontosan 1"


def check_not_full(solution, stdout):
    """a majdnem teljeset továbbra is visszautasítja"""
    for reszek in (
        [],
        [0.33, 0.33, 0.33],
        [0.34, 0.33, 0.34],
        [0.5, 0.49],
        [0.99],
        [0.3, 0.3],
        [0.5, 0.5, 0.01],
        [1, 1],
    ):
        assert not solution.teljes(list(reszek)), f"teljes({reszek!r}) értéke False kellene, mert az összeg nem 1"
