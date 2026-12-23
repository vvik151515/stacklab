"""F7 pb-must: mondatból teendő."""

# ruff: noqa: F821 - the check runner provides predicted


def check_strict(solution, stdout):
    """feltétlen és ajánlott"""
    predicted("ures", "hiba", "a mondatában MUST NOT áll")
    predicted("hosszu", "figyelmeztetés", "a SHOULD ajánlás, okkal el lehet térni tőle")


def check_free(solution, stdout):
    """szabadság és tájékoztatás"""
    predicted("szamos", "elfogadja", "a MAY megengedi, tehát a programnak készen kell állnia rá")
    predicted("billentyuzet", "nem követelmény", "nincs benne kulcsszó, és a névről sem mond semmit")
