"""M1 pb-sorsol: súlyozott időjárás. Sok húzás aránya, bő tűréssel."""


def check_kind(solution, stdout):
    """egyetlen szót ad vissza"""
    got = solution.idojaras()
    assert got in ("napos", "esős", "jégeső"), f"a három időjárás egyike kellene szövegként, de {got!r} lett"


def check_shares(solution, stdout):
    """az arányok a valódi hónapot követik"""
    draws = [solution.idojaras() for _ in range(20000)]
    for name, want in (("napos", 20 / 30), ("esős", 9 / 30), ("jégeső", 1 / 30)):
        got = sum([d == name for d in draws]) / len(draws)
        assert abs(got - want) < 0.025, f"a {name} aránya kb. {want:.2f} kellene legyen, 20 000 húzásból {got:.2f} lett"


def check_follows_the_counts(solution, stdout):
    """más hónapra is a darabszámokat használja"""
    solution.NAPOK.clear()
    solution.NAPOK.update({"napos": 1, "köd": 3})
    draws = [solution.idojaras() for _ in range(8000)]
    got = sum([d == "köd" for d in draws]) / len(draws)
    assert abs(got - 0.75) < 0.04, f"1 napos és 3 ködös napnál a köd aránya kb. 0.75 legyen, de {got:.2f} lett"
