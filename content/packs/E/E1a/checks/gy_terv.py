"""E1a gy-terv: a keresés terve három feltevéssel."""

# ruff: noqa: F821 - the check runner provides predicted


def check_excluded(solution, stdout):
    """amit a bejelentés kizár"""
    predicted("kizarva", "A", "ha kétszer futna a program, mindenki két levelet kapna")


def check_evidence(solution, stdout):
    """mit mond egy megfigyelés"""
    predicted("lista", "B", "három cím csak a kis- és nagybetűben tér el egy másiktól")
    predicted("jovo_het", "nem feltétlenül", "az újrapróbálkozás hetente másnál fordulhat elő")


def check_trial(solution, stdout):
    """a próba"""
    predicted("pelda", "ugyanaz a cím kétféle írással", "a feltevés erről a két sorról szól, másra nincs szükség")
    predicted("cimzett", "saját magadnak", "a keresés ne okozzon újabb bejelentést")
