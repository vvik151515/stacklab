"""F1 pb-rendeles: visszaigazolás csak akkor, ha a rendelés a lemezen van."""


class _Letters(list):
    """Minden levélnél feljegyzi, mi volt éppen a lemezen."""

    def __init__(self, solution):
        super().__init__()
        self.solution = solution
        self.on_disk = {}

    def append(self, number):
        self.on_disk[number] = number in self.solution.lemez
        super().append(number)


def _order(solution, *numbers):
    solution.lemez.clear()
    solution.memoria.clear()
    solution.levelek = _Letters(solution)
    for number in numbers:
        solution.rendel(number, "3 anya")
    return solution.levelek


def check_stored(solution, stdout):
    """a rendelés a lemezre kerül"""
    _order(solution, 7, 8)
    assert solution.lemez == {7: "3 anya", 8: "3 anya"}, f"két rendelés után a lemezen ez van: {solution.lemez}"


def check_confirmed(solution, stdout):
    """minden rendelésről megy levél, egyszer"""
    letters = _order(solution, 7, 8)
    assert list(letters) == [7, 8], f"a 7-es és a 8-as rendelés után ezek a levelek mentek ki: {list(letters)}"


def check_order(solution, stdout):
    """a levél idején már a lemezen van"""
    letters = _order(solution, 7, 8)
    early = [number for number, stored in letters.on_disk.items() if not stored]
    assert not early, (
        f"a {early[0]}. rendelésről levél ment, amikor még csak a memóriában volt; mi van, ha ekkor megy el az áram?"
    )
