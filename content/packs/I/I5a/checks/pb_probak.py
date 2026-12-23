"""I5a pb-probak: a két határ két oldala, még a program előtt."""


def _dij(napok):
    if napok <= 14:
        return 0
    return 2000 if napok > 30 else 500


BAD = [
    ("up to 14 days", lambda n: 500 if n == 14 else _dij(n)),
    ("up to 14 days", lambda n: 0 if n == 15 else _dij(n)),
    ("more than 30 days", lambda n: 2000 if n == 30 else _dij(n)),
    ("more than 30 days", lambda n: 500 if n == 31 else _dij(n)),
]


def check_shape(solution, stdout):
    """legfeljebb öt pár"""
    probak = solution.probak
    assert probak, "üres a lista, így egyetlen hibás program sem bukna el"
    for proba in probak:
        assert isinstance(proba, tuple) and len(proba) == 2, f"egy próba egy pár: (napok, várt díj); ez jött: {proba!r}"
    assert len(probak) <= 5, f"legfeljebb öt próba lehet, nálad {len(probak)} van; melyik kettő szűri ki ugyanazt a hibát?"


def check_expected(solution, stdout):
    """a várt díjak"""
    for napok, vart in solution.probak:
        assert vart == _dij(napok), (
            f"{napok} napra {vart} forintot vársz, a leírás mást mond; melyik esethez tartozik a {napok}?"
        )


def check_catches(solution, stdout):
    """hibás programok"""
    for phrase, bad in BAD:
        assert any(bad(napok) != _dij(napok) for napok, _ in solution.probak), (
            f"van olyan hibás program, amelyik minden próbádon átmegy: a „{phrase}” határát egy nappal elcsúsztatta"
        )
