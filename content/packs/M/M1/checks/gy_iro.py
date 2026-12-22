"""M1 gy-iro: étlapíró. A sorsolást sok húzás arányával ellenőrizzük, bő tűréssel."""

LOOP = {"<": {"és": 1}, "és": {"és": 60, ".": 1}}


def _share(draws, name):
    return sum([d == name for d in draws]) / len(draws)


def check_weights(solution, stdout):
    """valaszt: a gyakoriságok arányában"""
    for row, name, want in (({"rántott": 8, "spenótos": 1}, "spenótos", 1 / 9), ({"a": 1, "b": 3}, "b", 0.75)):
        got = _share([solution.valaszt(row) for _ in range(12000)], name)
        assert abs(got - want) < 0.03, f"{row} sorából a {name!r} aránya kb. {want:.2f} legyen, de 12 000 húzásból {got:.2f} lett"


def check_one_word(solution, stdout):
    """valaszt: egyetlen szót ad"""
    got = solution.valaszt({"hús": 2})
    assert got == "hús", f"'hús' kellene, de {got!r} lett"


def check_limit(solution, stdout):
    """nev: a hosszkorlát pontos"""
    for limit in (1, 4, 7):
        lengths = {len(solution.nev(LOOP, limit)) for _ in range(200)}
        assert max(lengths) == limit, f"leghosszabb={limit} mellett a leghosszabb név {limit} darab legyen, de {max(lengths)} lett"


def check_end(solution, stdout):
    """nev: a pontnál megáll, és minden párja a modellből való"""
    menu = solution.ETLAP
    for _ in range(300):
        parts = solution.nev(menu, 6)
        told = f"nev(ETLAP, 6) eredménye {parts}"
        assert parts and "<" not in parts, f"{told}: a kezdőjel nem kell bele"
        assert "." not in parts[:-1], f"{told}: a pont után nem jöhet semmi"
        assert parts[-1] == "." or len(parts) == 6, f"{told}: pont vagy hat darab kellene"
        assert all(b in menu[a] for a, b in zip(["<", *parts], parts)), f"{told}: van benne olyan pár, amely nincs a modellben"
