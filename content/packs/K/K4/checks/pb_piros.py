"""K4 pb-piros: mit bizonyít a futás, mielőtt a program változna."""

# ruff: noqa: F821 - the check runner provides predicted


def check_missing(solution, stdout):
    """az új szabály hiánya"""
    predicted("a", "hiányzik", "a várt és a kapott érték is ott van; melyik szabályban térnek el?")
    predicted("e", "hiányzik", "AssertionError csak egy állításnál keletkezik, és az 59. nap még tél")


def check_not_there(solution, stdout):
    """az új esetig el sem jutott"""
    predicted("b", "el sem jutott", "SyntaxError esetén a fájl egyetlen sora sem fut le")
    predicted("d", "el sem jutott", "az import a teszt első sora, és már az is elbukott")


def check_known(solution, stdout):
    """zöld, változtatás nélkül"""
    predicted("c", "már tudja", "az eset lefutott és átment, pedig a programhoz még nem nyúltál")
