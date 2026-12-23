"""P6 pb-nevreszek: két eredmény egy tuple-ben."""


def check_two(solution, stdout):
    """két részből álló név"""
    got = solution.nevreszek("Kis Béla")
    assert got == ("Kis", "Béla"), f"nevreszek('Kis Béla') értéke ('Kis', 'Béla') kellene, de {got!r} lett"


def check_three(solution, stdout):
    """az első szóköznél vág"""
    got = solution.nevreszek("Nagy Anna Mária")
    assert got == ("Nagy", "Anna Mária"), (
        f"nevreszek('Nagy Anna Mária') értéke ('Nagy', 'Anna Mária') kellene, de {got!r} lett"
    )


def check_output(solution, stdout):
    """a program kimenete"""
    assert stdout.strip() == "Anna Kovács", f"'Anna Kovács' kellene, ez jött: {stdout.strip()!r}"
