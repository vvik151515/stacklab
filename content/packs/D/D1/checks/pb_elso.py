"""D1 pb-elso: az első találat indul el."""

# ruff: noqa: F821 - the check runner provides predicted


def check_first(solution, stdout):
    """a lista sorrendje dönt"""
    predicted("elso", "python39", "ez az első mappa, amelyben van python.exe")
    predicted("masodik", "python312", "csak itt van pythonw.exe")


def check_none(solution, stdout):
    """elgépelt név"""
    predicted("harmadik", "sehonnan", "ilyen nevű program egyik mappában sincs")


def check_old_list(solution, stdout):
    """a nyitott terminál a régi listát ismeri"""
    predicted("negyedik", "python39", "a listát az induláskor kapta meg, a változásról nem tud")
