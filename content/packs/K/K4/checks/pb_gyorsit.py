"""K4 pb-gyorsit: ugyanaz a viselkedés, egyetlen végigolvasással."""

import random

COUNT = [0]


class _Plate(str):
    """Szöveg, amely számolja, hányszor hasonlítják össze."""

    def __eq__(self, other):
        COUNT[0] += 1
        return str.__eq__(self, other)

    __hash__ = str.__hash__


def _second_visits(naplo):
    latott, lista = [], []
    for rendszam in naplo:
        if latott.count(rendszam) == 1:
            lista.append(rendszam)
        latott.append(rendszam)
    return lista


def _first_visits(naplo):
    return [r for i, r in enumerate(naplo) if r not in naplo[:i] and naplo.count(r) > 1]


def check_cases(solution, stdout):
    """az ESETEK a mostani működést rögzítik"""
    esetek = [(list(naplo), list(vart)) for naplo, vart in solution.ESETEK]
    assert len(esetek) >= 3, f"legalább három eset kell, most {len(esetek)} van"
    for naplo, vart in esetek:
        assert _second_visits(naplo) == vart, (
            f"az eredeti függvény erre a naplóra: {naplo!r} ezt adja: {_second_visits(naplo)!r}, az esetben viszont {vart!r} áll"
        )


def check_order_case(solution, stdout):
    """az esetekből a sorrend is kiderül"""
    naplok = [list(naplo) for naplo, _ in solution.ESETEK]
    jo = any(_first_visits(naplo) != _second_visits(naplo) for naplo in naplok)
    assert jo, (
        "az eseteidből nem derül ki a sorrend: mindegyik ugyanazt adná akkor is, ha az első érkezés szerint állnának a rendszámok"
    )


def check_same(solution, stdout):
    """kívülről semmi nem változott"""
    veletlen = random.Random(4)
    naplok = [[], ["A"], ["A", "A"], ["A", "B", "B", "A"], ["A", "A", "A"]]
    naplok += [[veletlen.choice("ABCDE") for _ in range(veletlen.randint(2, 9))] for _ in range(200)]
    for naplo in naplok:
        got = solution.visszatero(list(naplo))
        assert got == _second_visits(naplo), (
            f"visszatero({naplo!r}) értéke eddig {_second_visits(naplo)!r} volt, most {got!r}"
        )


def check_once(solution, stdout):
    """a naplót csak egyszer olvassa végig"""
    naplo = [_Plate(f"R{i}") for i in range(600)] + [_Plate("R7"), _Plate("R3"), _Plate("R7")]
    COUNT[0] = 0
    got = solution.visszatero(naplo)
    osszesen = COUNT[0]
    assert [str(r) for r in got] == ["R7", "R3"], f"hosszú naplónál a két visszatérő R7 és R3, de {got!r} lett"
    assert osszesen < 10 * len(naplo), (
        f"{len(naplo)} sornál {osszesen} összehasonlítás történt: a függvény soronként újra végignézi a naplót"
    )
