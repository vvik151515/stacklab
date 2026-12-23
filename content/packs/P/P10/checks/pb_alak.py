"""P10 pb-alak: alak vagy tartalom."""

# ruff: noqa: F821 - the check runner provides predicted


def check_minus(solution, stdout):
    """mínusz ár"""
    predicted("a", 'tartalom', 'a json.loads be tudja olvasni? A mínusz szám szabályos JSON')


def check_comma(solution, stdout):
    """felesleges vessző"""
    predicted("b", 'alak', 'a vessző után még egy kulcsnak kellene jönnie')


def check_quoted(solution, stdout):
    """ár idézőjelben"""
    predicted("c", 'tartalom', 'beolvasható, csak szám helyett szöveg lesz belőle')


def check_extra(solution, stdout):
    """ismeretlen mező"""
    predicted("d", 'jó', 'az ár és a név rendben van; árt valakinek a plusz mező?')


def check_space(solution, stdout):
    """szóköz a számban"""
    predicted("e", 'alak', 'a JSON-ban a számjegyek között nem állhat szóköz')


def check_list(solution, stdout):
    """lista a szótár körül"""
    predicted("f", 'tartalom', 'szabályos JSON, de mi a legkülső szint, és mit vár a program?')


def check_open(solution, stdout):
    """hiányzó zárójel"""
    predicted("g", 'alak', 'a szöveg véget ért, mielőtt a szótár lezárult volna')
