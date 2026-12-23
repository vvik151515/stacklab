"""F2 pb-halozat: hálózat az utolsó bájtból."""

# ruff: noqa: F821 - the check runner provides predicted


def check_same(solution, stdout):
    """70 és 100"""
    predicted("elso", "igen", "mi marad belőlük, ha csak a 128-as és a 64-es bitet hagyod meg?")


def check_other(solution, stdout):
    """60 és 70"""
    predicted("masodik", "nem", "a 64 határ: a 60 alatta van, a 70 fölötte")


def check_hosts(solution, stdout):
    """/28"""
    predicted("gepek", 14, "négy bit marad a gépeknek, és két cím foglalt")
