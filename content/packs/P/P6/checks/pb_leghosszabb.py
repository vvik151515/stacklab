"""P6 pb-leghosszabb: rendezés kulccsal, szelettel."""

WORDS = ["szerver", "fa", "alkalmazás", "port", "hálózat"]


def check_order(solution, stdout):
    """a leghosszabb elöl, egyformáknál az eredeti sorrend"""
    got = solution.leghosszabbak(list(WORDS), 3)
    want = ["alkalmazás", "szerver", "hálózat"]
    assert got == want, f"{want} kellene, de {got!r} lett"


def check_count(solution, stdout):
    """a darab számít: 1, 0 és több, mint ahány szó van"""
    for darab, want in ((1, ["alkalmazás"]), (0, []), (9, ["alkalmazás", "szerver", "hálózat", "port", "fa"])):
        got = solution.leghosszabbak(list(WORDS), darab)
        assert got == want, f"{darab} szónál {want} kellene, de {got!r} lett"


def check_untouched(solution, stdout):
    """a kapott lista nem változik"""
    data = list(WORDS)
    solution.leghosszabbak(data, 2)
    assert data == WORDS, "a függvény átrendezte a hívó listáját: sorted kell, nem sort"
