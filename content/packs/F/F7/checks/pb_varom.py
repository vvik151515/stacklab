"""F7 pb-varom: a zfill különleges esetei."""

# ruff: noqa: F821 - the check runner provides predicted


def check_usual(solution, stdout):
    """szokásos és üres"""
    predicted("szokasos", "007", "a teljes hossz a width")
    predicted("ures", "00", "az üres szöveg hossza 0, mindkét hely feltöltendő")


def check_longer(solution, stdout):
    """a hosszabb szöveg"""
    predicted("hosszabb", "2027", "az utolsó mondat szól arról, mi van, ha a szöveg már elég hosszú")


def check_sign(solution, stdout):
    """előjel"""
    predicted("elojeles", "-005", "after the sign: a nullák az előjel után kerülnek, és az előjel is számít a hosszba")
