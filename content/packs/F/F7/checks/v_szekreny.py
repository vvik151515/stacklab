"""F7 v-szekreny: Locker Label Format 1.2."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def _all(solution, labels, want):
    for label in labels:
        _eq(solution.minosit(label), want, f"minosit({label!r})")


def check_good(solution, stdout):
    """szabályos címkék"""
    _all(solution, ("A-0-1", "F-9-999", "C-3-20"), "rendben")


def check_parts(solution, stdout):
    """1. pont: három rész"""
    _all(solution, ("B-2", "B-2-17-1", "", "B 2-17"), "hibás")


def check_building_and_floor(solution, stdout):
    """2. és 3. pont"""
    _all(solution, ("G-2-17", "b-2-17", "AB-2-17", "-2-17", "B-12-7", "B--7", "B-x-7"), "hibás")


def check_number(solution, stdout):
    """4. pont: hossz és számjegyek"""
    _all(solution, ("B-2-", "B-2-1234", "B-2-1a", "B-2-0123"), "hibás")


def check_should(solution, stdout):
    """4. pont: a kezdő nulla csak figyelmeztetés"""
    _all(solution, ("B-2-017", "B-2-0", "B-2-07"), "figyelmeztetés")


def check_comment(solution, stdout):
    """5. pont: a megjegyzés nem számít"""
    _all(solution, ("B-2-17 rossz-zár", "B-2-17 2 kulcs kell"), "rendben")
    _all(solution, ("B-2-017 új",), "figyelmeztetés")
    _all(solution, ("B-2 17-es",), "hibás")
