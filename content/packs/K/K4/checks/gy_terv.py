"""K4 gy-terv: a buszos program lépései."""

# ruff: noqa: F821 - the check runner provides predicted


def check_start(solution, stdout):
    """a kezdés"""
    predicted("elso", "jellemző teszt", "három függvényhez nyúlsz, és nincs, ami jelezné, ha valami elromlik")
    predicted("valtozik", 0, "az átalakítás bizonyítéka a változatlan teszt")


def check_fix(solution, stdout):
    """a hiba"""
    predicted("eset", "B", "ez a bejelentés adata; délben a program jól működik")
    predicted("atment", "az esetet nézem át", "az eset nem azt a hibát idézi elő")


def check_split(solution, stdout):
    """a szétválasztás"""
    predicted("egyben", "külön jobb", "így a menetrend visszavonása nem viszi magával a javítást")
