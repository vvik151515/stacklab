"""F7 pb-csapat: véletlen csapatok, az eredeti névsor változatlan."""

import random


def _teams(solution, nevek, letszam):
    before = list(nevek)
    got = [list(csapat) for csapat in solution.csapatok(nevek, letszam)]
    assert nevek == before, f"a hívás után a névsor {nevek!r} lett, pedig {before!r} volt: a kapott lista nem változhat"
    egyben = [nev for csapat in got for nev in csapat]
    assert sorted(egyben) == sorted(before), f"csapatok({before!r}, {letszam}): mindenki egyszer kell, de {got!r} lett"
    return got


def check_sizes(solution, stdout):
    """a csapatok létszáma; csak az utolsó lehet kisebb"""
    nevek = ["Anna", "Bence", "Csaba", "Dóra", "Emma", "Fanni", "Gergő"]
    for letszam, want in ((2, [2, 2, 2, 1]), (3, [3, 3, 1]), (7, [7]), (10, [7]), (1, [1] * 7)):
        got = [len(csapat) for csapat in _teams(solution, nevek, letszam)]
        assert got == want, f"{len(nevek)} név, {letszam} fős csapatok: a létszámok {want} kellene, de {got} lett"
    assert _teams(solution, [], 2) == [], "üres névsorból nincs csapat"


def check_random(solution, stdout):
    """tényleg véletlen: sok sorsolásból mindenki kerül az első csapatba"""
    nevek = ["Anna", "Bence", "Csaba", "Dóra", "Emma", "Fanni"]
    random.seed(12)
    elsok = {_teams(solution, nevek, 2)[0][0] for _ in range(200)}
    assert elsok == set(nevek), f"200 sorsolásból csak ők álltak az első helyen: {sorted(elsok)}"
