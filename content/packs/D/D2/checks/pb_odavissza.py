"""D2 pb-odavissza: teszt egy oda-vissza párhoz."""


def _to(szin):
    return "".join(f"{szam:02X}" for szam in szin)


def _back(kod):
    return int(kod[0:2], 16), int(kod[2:4], 16), int(kod[4:6], 16)


def _passes(teszt, kodba, vissza):
    try:
        teszt(kodba, vissza)
    except Exception:
        return False
    return True


def _caught(teszt, name, kodba, vissza):
    assert not _passes(teszt, kodba, vissza), f"a teszt átengedi ezt a hibás párt: {name}"


def check_good(solution, stdout):
    """a jó párt átengedi"""
    assert _passes(solution.teszt, _to, _back), "a teszt a jó függvénypárt is megbuktatja; nézd át a várt értékeket"


def check_one_side(solution, stdout):
    """megfogja, ha csak az egyik függvény rossz"""
    _caught(solution.teszt, "a vissza felcseréli a vöröset és a kéket", _to, lambda kod: _back(kod)[::-1])
    _caught(
        solution.teszt, "a vissza a kék helyett is a zöldet olvassa", _to, lambda kod: (*_back(kod)[:2], _back(kod)[1])
    )


def check_padding(solution, stdout):
    """megfogja az elmaradt nullát"""
    _caught(
        solution.teszt,
        "a kodba a 16-nál kisebb számoknál elhagyja a nullát",
        lambda szin: "".join(f"{szam:X}" for szam in szin),
        _back,
    )


def check_both_order(solution, stdout):
    """megfogja, ha mindkét függvény a kékkel kezdi"""
    _caught(
        solution.teszt, "mindkét függvény a kékkel kezdi", lambda szin: _to(szin[::-1]), lambda kod: _back(kod)[::-1]
    )


def check_both_base(solution, stdout):
    """megfogja, ha mindkét függvény tízes számrendszerben dolgozik"""

    def vissza(kod):
        return int(kod[0:3]), int(kod[3:6]), int(kod[6:9])

    _caught(
        solution.teszt,
        "mindkét függvény tízes számrendszerben dolgozik",
        lambda szin: "".join(f"{szam:03}" for szam in szin),
        vissza,
    )
