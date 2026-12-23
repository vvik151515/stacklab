"""P5 pb-vonal: két elhagyható paraméter."""


def check_defaults(solution, stdout):
    """argumentum nélkül 20 kötőjel"""
    got = solution.vonal()
    assert got == "-" * 20, f"vonal() 20 kötőjelet ad vissza, de {got!r} jött"


def check_one(solution, stdout):
    """csak a hossz, vagy csak a jel"""
    assert solution.vonal(5) == "-----", f"vonal(5) értéke '-----' kellene, de {solution.vonal(5)!r} lett"
    got = solution.vonal(jel="=")
    assert got == "=" * 20, f"vonal(jel='=') 20 egyenlőségjelet ad vissza, de {got!r} jött"
    assert solution.vonal(hossz=3) == "---", f"vonal(hossz=3) értéke '---' kellene, de {solution.vonal(hossz=3)!r} lett"


def check_both(solution, stdout):
    """mindkettő, és a kiírt négy sor"""
    assert solution.vonal(8, "*") == "********", f"vonal(8, '*') nyolc csillag, de {solution.vonal(8, '*')!r} jött"
    want = ["-" * 20, "-----", "=" * 20, "********"]
    assert stdout.split() == want, f"a kimenet ez a négy sor kellene legyen: {want}; ez jött: {stdout.split()}"
