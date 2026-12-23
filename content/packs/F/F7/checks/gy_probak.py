"""F7 gy-probak: próbaesetek egy előíráshoz."""

# ruff: noqa: F821 - the check runner provides predicted


def check_one_rule(solution, stdout):
    """csak egy szabályt sértenek"""
    predicted("nagybetu", "a123", "olyan kód kell, amely minden más szempontból jó")
    predicted("nullak", "A000", "olyan kód kell, amely minden más szempontból jó")


def check_shape(solution, stdout):
    """az alak"""
    predicted("alak", "A123-", "az elhagyható rész vagy egészben van ott, vagy sehogy")


def check_edges(solution, stdout):
    """ajánlás és határ"""
    predicted("figyelmeztetes", "A123-0", "erről a SHOULD NOT mondat szól")
    predicted("hatar", "A001", "a három számjegy majdnem csupa nulla, de még jó")
