"""P7 pb-megfordit: megfordított szótár két egyforma értékkel."""

# ruff: noqa: F821 - the check runner provides predicted


def check_length(solution, stdout):
    """darab: hány kulcs marad"""
    predicted("darab", 2, "az új kulcsok a szobaszámok; hány különböző szoba van?")


def check_last(solution, stdout):
    """tizenkettes: ki marad meg"""
    predicted("tizenkettes", "Csilla", "ugyanahhoz a kulcshoz kétszer kerül érték; melyik írja felül a másikat?")


def check_keys(solution, stdout):
    """van_anna: mi a kulcs most"""
    predicted("van_anna", False, "az in a kulcsokat nézi, és azok most a szobák")
