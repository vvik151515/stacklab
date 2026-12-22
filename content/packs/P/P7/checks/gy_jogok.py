"""P7 gy-jogok: elvárt és tényleges csoporttagság összevetése."""


def _check(solution, need, have, want, note):
    got = solution.felulvizsgal(need, have)
    assert got == want, f"felulvizsgal({need}, {have}) értéke {want} kellene, de ez lett: {got}. {note}"


def _row(missing=(), extra=()):
    return {"hiányzik": list(missing), "fölös": list(extra)}


def check_both(solution, stdout):
    """hiányzó és fölös csoport egy embernél"""
    want = {"anna": _row(["pénzügy"], ["admin"])}
    _check(solution, {"anna": ["vpn", "pénzügy"]}, {"anna": ["vpn", "admin"]}, want, "Figyelj a két irányra.")


def check_clean(solution, stdout):
    """akinél nincs eltérés, nem szerepel"""
    _check(solution, {"bela": ["vpn"]}, {"bela": ["vpn"]}, {}, "Aki rendben van, maradjon ki.")
    _check(solution, {}, {}, {}, "")


def check_only_one_side(solution, stdout):
    """új belépő és kilépett munkatárs"""
    want = {"dani": _row(["vpn"]), "csilla": _row([], ["admin", "vpn"])}
    _check(solution, {"dani": ["vpn"]}, {"csilla": ["vpn", "admin"]}, want, "Mindkét szótár neveit meg kell nézni.")


def check_repeats(solution, stdout):
    """ismétlődés és más sorrend nem eltérés"""
    _check(solution, {"anna": ["a", "b", "a"]}, {"anna": ["b", "a"]}, {}, "Az ismétlődés és a sorrend nem számít.")


def check_sorted(solution, stdout):
    """a listák rendezettek"""
    names = ["zeta", "beta", "gamma", "alfa", "delta"]
    _check(solution, {"anna": names}, {"anna": []}, {"anna": _row(sorted(names))}, "A listák legyenek rendezettek.")


def check_untouched(solution, stdout):
    """a kapott adatok nem változnak"""
    need, have = {"anna": ["b", "a"]}, {"bela": ["d", "c"]}
    solution.felulvizsgal(need, have)
    assert (need, have) == ({"anna": ["b", "a"]}, {"bela": ["d", "c"]}), "a függvény átírta a kapott szótárakat"
