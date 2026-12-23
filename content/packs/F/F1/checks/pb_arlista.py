"""F1 pb-arlista: minden árat egyszer kell a lemezről elhozni."""


def _count(solution, orders, total, reads):
    solution.naplo.clear()
    got = solution.vegosszeg(list(orders))
    assert got == total, f"{orders}: a végösszeg {total} kellene, de {got!r} lett"
    assert sorted(solution.naplo) == sorted(reads), (
        f"{orders}: ezeket kellene a lemezről kérni: {sorted(reads)}, de ezeket kérted: {sorted(solution.naplo)}"
    )


def check_repeated(solution, stdout):
    """ismétlődő termék csak egyszer jön a lemezről"""
    _count(solution, ["csavar", "anya", "csavar", "csavar", "anya"], 52, ["csavar", "anya"])


def check_needed(solution, stdout):
    """csak az kerül elő, amire szükség van"""
    _count(solution, ["alátét"], 3, ["alátét"])
    _count(solution, [], 0, [])


def check_all(solution, stdout):
    """minden termék, vegyes sorrendben"""
    _count(solution, ["anya", "alátét", "anya", "csavar"], 31, ["anya", "alátét", "csavar"])
