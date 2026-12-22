"""E1a v-klub: a filmklub szavazása."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_changed_vote(solution, stdout):
    """1. bejelentés: a későbbi szavazat felülír"""
    _eq(solution.eredmeny(["Anna;A;5", "Anna;A;2"]), [("A", 2)], "az érték")
    _eq(solution.eredmeny(["Anna;A;1", "Béla;A;3", "Anna;A;5"]), [("A", 8)], "az érték")


def check_ties(solution, stdout):
    """2. bejelentés: egyenlőségnél ábécérend"""
    _eq(solution.eredmeny(["Anna;C;3", "Anna;A;3", "Anna;B;4"]), [("B", 4), ("A", 3), ("C", 3)], "az érték")


def check_names(solution, stdout):
    """3. bejelentés: a név kis- és nagybetűje nem számít"""
    _eq(solution.eredmeny(["Péter;A;4", " PÉTER ;A;2", "péter;A;3"]), [("A", 3)], "az érték")


def check_still_good(solution, stdout):
    """ami eddig jó volt"""
    _eq(solution.eredmeny(["Anna;A;4", "Béla;A;5", "Anna; B ;5", "Béla;B;1"]), [("A", 9), ("B", 6)], "az érték")
    _eq(solution.eredmeny(["Anna;Kígyó;4", "Anna;kígyó;5"]), [("kígyó", 5), ("Kígyó", 4)], "két különböző film: az érték")
    _eq(solution.eredmeny([]), [], "szavazat nélkül az érték")
