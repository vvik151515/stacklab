"""M1 v-visszalepes: jóslás két szóból, visszalépéssel egyre."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"

TEXT = ["a b c .", "a b c .", "x b d .", "y b d .", "z b d ."]


def _models(solution):
    return solution.tanit(TEXT, 2), solution.tanit(TEXT, 1)


def check_training(solution, stdout):
    """tanit: tuple kulcsok, kezdőjelekkel"""
    _eq(solution.tanit(["a b ."], 1), {("<",): {"a": 1}, ("a",): {"b": 1}, ("b",): {".": 1}}, "tanit(['a b .'], 1)")
    _eq(solution.tanit(["a b ."], 2), {("<", "<"): {"a": 1}, ("<", "a"): {"b": 1}, ("a", "b"): {".": 1}}, "tanit(['a b .'], 2)")


def check_two_first(solution, stdout):
    """josol: előbb a kétszavas környezet dönt"""
    two, one = _models(solution)
    _eq(solution.josol(two, one, ["<", "a", "b"]), "c", "josol(…, ['<', 'a', 'b']), ahol 'a b' után mindig 'c' jött,")
    _eq(solution.josol(two, one, ["<", "<"]), "a", "josol(…, ['<', '<'])")


def check_back_off(solution, stdout):
    """josol: ismeretlen párnál az egyszavas"""
    two, one = _models(solution)
    _eq(solution.josol(two, one, ["<", "q", "b"]), "d", "josol(…, ['<', 'q', 'b']), ahol 'q b' ismeretlen, 'b' után viszont 'd' a gyakoribb,")


def check_unknown(solution, stdout):
    """josol: None, ha egyik sem ismeri"""
    two, one = _models(solution)
    _eq(solution.josol(two, one, ["<", "b", "q"]), None, "josol(…, ['<', 'b', 'q'])")


def check_hits(solution, stdout):
    """talalatok: minden darab számít, a pont is"""
    two, one = _models(solution)
    for text, want in ((["a b c ."], 4), (["q b d ."], 2), (["a b c .", "q b d ."], 6), (["q ."], 0), ([], 0)):
        _eq(solution.talalatok(two, one, text), want, f"talalatok(…, {text})")
