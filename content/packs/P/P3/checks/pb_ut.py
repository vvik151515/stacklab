"""P3 pb-ut: melyik ág fut le, és melyik soha."""

# ruff: noqa: F821 - the check runner provides predicted


def check_paths(solution, stdout):
    """85, 40 és 39 pont"""
    predicted("p85", "megfelelt", "kezdd felül: igaz-e a 85-re az első feltétel? Ha igen, a keresés ott megáll")
    predicted("p40", "megfelelt", "a >= 40 feltételnek a pontosan 40 is megfelel")
    predicted("p39", "nem felelt meg", "ha egyik feltétel sem igaz, az else ága fut le")


def check_never(solution, stdout):
    """a szöveg, amely soha nem jelenik meg"""
    predicted("soha", "kiváló", "keress olyan pontszámot, amelyre az első feltétel hamis, a második igaz")
