"""F1 pb-diagnozis: a kérdések sorrendjében."""

# ruff: noqa: F821 - the check runner provides predicted


def check_mail(solution, stdout):
    """levelező"""
    predicted("levelezo", "lemez", "nincs lapcsere, a processzor mégis az olvasásra vár")


def check_web(solution, stdout):
    """webszerver"""
    predicted("webszerver", "memória", "a wa is magas, de mi okozza? Az első kérdésnél dől el")


def check_counting(solution, stdout):
    """számoló"""
    predicted("szamolo", "processzor", "31 futásra kész folyamat jut 8 magra")


def check_idle(solution, stdout):
    """címtár"""
    predicted("cimtar", "kívül", "ezen a gépen semmi sincs tele")
