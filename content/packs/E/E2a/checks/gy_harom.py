"""E2a gy-harom: melyik válasz felel meg a leírásnak."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


GOOD = {
    "jó-képlet": lambda szal, ar: (szal - szal // 4) * ar,
    "jó-ciklus": lambda szal, ar: sum(ar for i in range(1, szal + 1) if i % 4 != 0),
}
BAD = {
    "egyszer ad kedvezményt": lambda szal, ar: szal * ar - (ar if szal >= 4 else 0),
    "25 százalék": lambda szal, ar: szal * ar * 0.75,
    "minden ötödik ingyen": lambda szal, ar: (szal - szal // 5) * ar,
    "már a harmadiknál enged": lambda szal, ar: (szal - (szal + 1) // 4) * ar,
    "csak a teljes négyeseket számolja": lambda szal, ar: szal // 4 * 3 * ar,
    "nincs kedvezmény": lambda szal, ar: szal * ar,
    "nulla szálnál is kér pénzt": lambda szal, ar: max(1, szal - szal // 4) * ar,
}


def check_good(solution, stdout):
    """a jó válaszokat elfogadja, ábécérendben"""
    _eq(solution.elfogad({"b": GOOD["jó-képlet"], "a": GOOD["jó-ciklus"]}), ["a", "b"], "két jó válasznál az érték")
    _eq(solution.elfogad({}), [], "válaszok nélkül az érték")


def check_bad(solution, stdout):
    """a hibás válaszokat elutasítja"""
    for name, f in BAD.items():
        assert solution.elfogad({"x": f}) == [], f"ezt a hibás választ elfogadta: {name}"


def check_mixed(solution, stdout):
    """vegyes válaszok"""
    _eq(solution.elfogad({**BAD, **GOOD}), ["jó-ciklus", "jó-képlet"], "az érték")
