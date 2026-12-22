"""M1 gy-nyelv: nyelvfelismerés betűpárokból."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_pairs(solution, stdout):
    """betuparok: szavanként, szóhatárral, kisbetűvel"""
    _eq(solution.betuparok("Egy só"), ["_e", "eg", "gy", "y_", "_s", "só", "ó_"], "betuparok('Egy só')")
    _eq(solution.betuparok("a"), ["_a", "a_"], "betuparok('a')")
    _eq(solution.betuparok("  AB   ab "), ["_a", "ab", "b_"] * 2, "betuparok('  AB   ab ')")
    _eq(solution.betuparok(""), [], "betuparok('')")


def check_share(solution, stdout):
    """arany: az ismétlődő pár többször számít"""
    for sample, text, want in (("ab", "ab", 1), ("ab", "ax", 1 / 3), ("ab", "ab ab xy", 6 / 9), ("ab", "xy", 0), ("ab", "", 0)):
        got = solution.arany(sample, text)
        assert abs(got - want) < 1e-9, f"arany({sample!r}, {text!r}) értéke {want:.3f} kellene, de {got!r} lett"


def check_language(solution, stdout):
    """nyelv: a nagyobb arány nyer"""
    for text, want in (("kék edény", "magyar"), ("the lost coin", "angol"), ("agyag szék", "magyar"), ("wooden box", "angol")):
        _eq(solution.nyelv(solution.MINTAK, text), want, f"nyelv(MINTAK, {text!r})")


def check_tie(solution, stdout):
    """nyelv: egyenlőségnél az első, nulla aránynál ismeretlen"""
    samples = {"egyik": "ab", "másik": "ba", "harmadik": "ab"}
    _eq(solution.nyelv(samples, "ab"), "egyik", f"nyelv({samples}, 'ab')")
    _eq(solution.nyelv(samples, "ba"), "másik", f"nyelv({samples}, 'ba')")
    for text in ("12", "", "xyz"):
        _eq(solution.nyelv(samples, text), "ismeretlen", f"nyelv({samples}, {text!r})")
