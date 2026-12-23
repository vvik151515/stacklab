"""O7a pb-melyik: melyik szöveg hol van."""

# ruff: noqa: F821 - the check runner provides predicted


def check_staged(solution, stdout):
    """az előkészített tartalom"""
    predicted("commitban", "Szia", "az add a pillanatnyi tartalmat másolta át")
    predicted("elokeszitve", "Kedves Panni", "az utolsó add másolta ide")


def check_lost(solution, stdout):
    """ami nem jutott tovább"""
    predicted("hanyban", 0, "ezt a változatot egyik add sem másolta át")
