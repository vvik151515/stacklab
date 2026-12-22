"""K4 pb-bizonyit: bizonyít-e a teszt."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


MISS, BAD, GOOD = "a teszt nem fogja meg a hibát", "a javítás nem jó", "bizonyított"


def check_example(solution, stdout):
    """a minta két sora"""
    regi, uj = solution.regi, solution.uj
    _eq(solution.bizonyit(lambda f: f(100, 107) == 7, regi, uj), MISS, "az első próba")
    _eq(solution.bizonyit(lambda f: f(340, 10) == 35, regi, uj), GOOD, "a második próba")


def check_all_four(solution, stdout):
    """mind a négy lehetőség"""
    good, bad = (lambda: 1), (lambda: 0)

    def teszt(f):
        return f() == 1

    _eq(solution.bizonyit(teszt, bad, good), GOOD, "rossz régi, jó új: az érték")
    _eq(solution.bizonyit(teszt, bad, bad), BAD, "rossz régi, rossz új: az érték")
    _eq(solution.bizonyit(teszt, good, good), MISS, "jó régi, jó új: az érték")
    _eq(solution.bizonyit(teszt, good, bad), MISS, "jó régi, rossz új: az érték")
