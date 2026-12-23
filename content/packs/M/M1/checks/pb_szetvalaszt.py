"""M1 pb-szetvalaszt: ami félre van téve, abból nem tanulunk."""


def _run(solution, mondatok):
    eredeti = list(mondatok)
    got = solution.szetvalaszt(mondatok)
    assert mondatok == eredeti, "a kapott lista ne változzon meg"
    assert isinstance(got, tuple) and len(got) == 2, f"két listát kell visszaadni, de {got!r} lett"
    return got


def check_overlap(solution, stdout):
    """nincs közös mondat"""
    tanito, felretett = _run(solution, ["a", "b", "a", "c", "d", "e", "e", "a", "f"])
    kozos = [mondat for mondat in tanito if mondat in felretett]
    assert not kozos, f"ezek a mondatok mindkét részben szerepelnek: {kozos}"
    assert tanito == ["b", "c", "d"], f"a tanító rész ['b', 'c', 'd'] kellene, de {tanito} lett"


def check_heldout(solution, stdout):
    """a félretett rész változatlan"""
    _, felretett = _run(solution, ["a", "b", "a", "c", "d", "e", "e", "a", "f"])
    assert felretett == ["a", "e", "f"], f"minden harmadik mondat kell: ['a', 'e', 'f'], de {felretett} lett"


def check_repeats_stay(solution, stdout):
    """a tanítóban maradhat ismétlődés"""
    tanito, _ = _run(solution, ["x", "x", "y", "x", "z"])
    assert tanito == ["x", "x", "x", "z"], f"['x', 'x', 'x', 'z'] kellene, de {tanito} lett: az ismétlődés is adat"
