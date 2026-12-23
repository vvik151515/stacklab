"""P10 pb-tipusok: milyen értéket ad a json.loads."""

# ruff: noqa: F821 - the check runner provides predicted


def check_list(solution, stdout):
    """lista három elemmel"""
    predicted("a", [1, 2.0, '3'], 'a JSON megőrzi, melyik szám és melyik szöveg; az idézőjeles elem szöveg marad')


def check_false(solution, stdout):
    """hamis érték"""
    predicted("b", {'kesz': False}, 'a false Python-párja nagybetűvel kezdődik, és nem szöveg')


def check_apostrophe(solution, stdout):
    """aposztróf"""
    predicted("c", 'hiba', 'nézd meg a táblázat harmadik sorát: milyen idézőjel lehet a JSON-ban?')


def check_null(solution, stdout):
    """null"""
    predicted("d", None, 'a null érvényes JSON, és van Python-párja; idézőjel nélkül írd')


def check_text(solution, stdout):
    """szöveg idézőjelben"""
    predicted("e", 'alma', 'a külső aposztrófok a Pythonhoz tartoznak; ami marad, az egy idézőjeles szöveg')


def check_bare(solution, stdout):
    """szöveg idézőjel nélkül"""
    predicted("f", 'hiba', 'idézőjel nélkül csak szám, true, false és null állhat a JSON-ban')
