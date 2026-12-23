"""D2 pb-sorrend: egy hibajavítás lépései."""

# ruff: noqa: F821 - the check runner provides predicted


def check_order(solution, stdout):
    """a négy lépés"""
    predicted("elso", "új teszt", "előbb azt kell leírni, amit a bejelentés állít")
    predicted("masodik", "elbukik-e", "ez bizonyítja, hogy a teszt erről a hibáról szól")
    predicted("harmadik", "javítás", "csak az elbukott teszt után van mihez igazodni")
    predicted("negyedik", "minden teszt", "a javítás mást is elronthatott")


def check_green(solution, stdout):
    """ha az új teszt nem bukik el"""
    predicted("zold", "újraolvasom a bejelentést", "a teszt nem azt próbálja, amiről a panasz szól")
