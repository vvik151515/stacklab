"""P7 gy-egyforma: akiknek ugyanazok a csoportjaik, egy listába kerülnek."""


def _expect(solution, tagsag, want):
    copy = {nev: list(csoportok) for nev, csoportok in tagsag.items()}
    got = solution.azonosak(tagsag)
    assert got == want, f"azonosak({copy}) értéke {want!r} kellene, de {got!r} lett"
    assert tagsag == copy, "a függvény megváltoztatta a kapott szótárt vagy valamelyik listáját"


def check_example(solution, stdout):
    """a feladat példája"""
    _expect(
        solution,
        {
            "eva": ["vpn"],
            "anna": ["vpn", "raktár"],
            "bela": ["vpn"],
            "csaba": ["raktár", "vpn", "vpn"],
            "dora": ["pénzügy"],
        },
        [["anna", "csaba"], ["bela", "eva"]],
    )


def check_order(solution, stdout):
    """más sorrendben felsorolt, sok csoport"""
    egyik = ["a", "b", "c", "d", "e", "f", "g", "h"]
    _expect(solution, {"y": list(reversed(egyik)), "x": egyik}, [["x", "y"]])


def check_subset(solution, stdout):
    """részben közös csoportok: nem ugyanaz"""
    _expect(solution, {"x": ["a", "b"], "y": ["a"], "z": ["b"]}, [])


def check_empty(solution, stdout):
    """csoport nélküliek is egyformák egymással; üres adatra üres lista"""
    _expect(solution, {"y": [], "x": [], "z": ["a"]}, [["x", "y"]])
    _expect(solution, {}, [])
