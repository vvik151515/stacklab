"""F2 gy-jogok: nyolcas jogosultságok bitjei."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_letters(solution, stdout):
    """jogok: minden bit a maga betűje"""
    for mode, want in (("754", "rwxr-xr--"), ("640", "rw-r-----"), ("000", "---------"), ("421", "r---w---x"), ("777", "rwxrwxrwx"), ("536", "r-x-wxrw-")):
        _eq(solution.jogok(mode), want, f"jogok({mode!r})")


def check_others(solution, stdout):
    """barki_irhatja: csak az utolsó jegy írás bitje számít"""
    for mode, want in (("777", True), ("666", True), ("602", True), ("702", True), ("754", False), ("640", False), ("775", False), ("644", False), ("220", False)):
        got = solution.barki_irhatja(mode)
        assert bool(got) == want, f"barki_irhatja({mode!r}) értéke {want} kellene, de {got!r} lett"


def check_output(solution, stdout):
    """a kiírás: 666 és 777 mellett van figyelmeztetés"""
    lines = [line.split() for line in stdout.splitlines() if line.strip()]
    warned = [line[0] for line in lines if "bárki" in line]
    assert warned == ["666", "777"], f"a figyelmeztetésnek a 666 és a 777 mellett kell állnia, de itt van: {warned}"
