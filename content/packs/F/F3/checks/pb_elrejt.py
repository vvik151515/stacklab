"""F3 pb-elrejt: betűk eltolása az ábécében, körbefordulással."""

ABC = "abcdefghijklmnopqrstuvwxyz"


def _expect(solution, szoveg, lepes, want):
    got = solution.elrejt(szoveg, lepes)
    assert got == want, f"elrejt({szoveg!r}, {lepes}) értéke {want!r} kellene, de {got!r} lett"


def check_example(solution, stdout):
    """a feladat példája, oda és vissza"""
    _expect(solution, "Xena, 9 óra", 13, "Kran, 9 óen")
    _expect(solution, "Kran, 9 óen", -13, "Xena, 9 óra")


def check_alphabet(solution, stdout):
    """a teljes ábécé kis- és nagybetűvel, minden lépéssel"""
    for lepes in (0, 1, 5, 25, 26, 30, -1, -27):
        k = lepes % 26
        eltolt = ABC[k:] + ABC[:k]
        _expect(solution, ABC, lepes, eltolt)
        _expect(solution, ABC.upper(), lepes, eltolt.upper())


def check_others(solution, stdout):
    """ami nem angol betű, változatlan marad"""
    jelek = "@[`{ 0123456789 áéíóöőúüű ÁÉÍÓÖŐÚÜŰ €\n"
    _expect(solution, jelek, 7, jelek)
    _expect(solution, "", 7, "")
