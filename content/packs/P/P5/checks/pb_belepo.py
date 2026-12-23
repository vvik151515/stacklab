"""P5 pb-belepo: négy árkategória, a határokkal."""


def check_borders(solution, stdout):
    """a határok két oldala: 5 és 6, 17 és 18, 64 és 65 év"""
    for kor, want in ((5, 0), (6, 1500), (17, 1500), (18, 3200), (64, 3200), (65, 1800)):
        got = solution.jegyar(kor)
        assert got == want, f"jegyar({kor}) értéke {want} kellene, de {got!r} lett"


def check_inside(solution, stdout):
    """a kategóriák közepe: 0, 10, 40, 90 év"""
    for kor, want in ((0, 0), (10, 1500), (40, 3200), (90, 1800)):
        got = solution.jegyar(kor)
        assert got == want, f"jegyar({kor}) értéke {want} kellene, de {got!r} lett"
