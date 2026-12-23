"""P5 pb-hatokor: helyi és globális név ugyanazzal a betűsorral."""

# ruff: noqa: F821 - the check runner provides predicted


def check_outer(solution, stdout):
    """a globális ar"""
    predicted("ar", 1000, "a függvényben értéket kapó ar helyi név, a globálisat nem érinti")


def check_returned(solution, stdout):
    """uj és vegso"""
    predicted("uj", 800, "a nyolcadik sor eredményét senki nem teszi el")
    predicted("vegso", 600, "ugyanabból az értékből indul, mint a nyolcadik sor")
