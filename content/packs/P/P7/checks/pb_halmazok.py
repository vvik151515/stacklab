"""P7 pb-halmazok: add, metszet, különbség, unió."""

# ruff: noqa: F821 - the check runner provides predicted


def check_length(solution, stdout):
    """hossz: ismétlődő elem felvétele után"""
    predicted("hossz", 4, "az egyik add olyan számot vett fel, amely már benne volt")


def check_common(solution, stdout):
    """kozos: ami mindkettőben megvan"""
    predicted("kozos", {3, 5}, "az 5 a második add óta az a halmazban is benne van")


def check_only_b(solution, stdout):
    """csak_b: a különbség iránya"""
    predicted("csak_b", {4}, "a b elemeiből indulj ki, és vedd ki, ami az a-ban is megvan")


def check_union(solution, stdout):
    """osszes: a közös elemek egyszer számítanak"""
    predicted("osszes", 5, "a közös elemek az unióban csak egyszer szerepelnek")
